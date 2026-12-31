"""What always holds when discouragement reaches other subjects (contributing/parts/discouragement_reaches_other_subjects.py).

A learner has one number for each subject: the discouragement left there, h. The model's own part takes h[here] off today's effort. This
part takes off h[here] + size x (all the other h, added up). From that it follows, for every size from -1 to 1:

  OFF       at size 0 it is the model's own part, bit for bit.
  NIGHT     every h fades by the same share overnight. Fading and then reading is reading and then fading.
  ADDS      failures add up: two lots of discouragement weigh as much together as one by one, so their order doesn't matter.
  TWO WAYS  carrying a share at the moment of the failure, or only when effort is asked for, is the same.
  ALL       at size 1 every subject suffers alike, whichever one the failures were in.
  OWN MOST  from 0 to 1 a subject with more discouragement of its own never suffers less than one with less.
  SIGN      above 0, discouragement elsewhere lowers effort; below 0 it raises it.

Each is tried with Hypothesis on the part itself, and each must fail for at least one wrong formula (WRONG), or it shows nothing.
What is assumed: numbers in the ranges the sheet gives, and one rate of fading for all subjects, as in the model.
Sums are compared up to 64 roundings of the largest number in them; OFF is compared bit for bit.

  PLUG      in the simulator, the part is handed the discouragement of this subject and of the others, and effort moves by the share.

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
left = st.lists(st.floats(-10, 10), min_size=SUBJECTS, max_size=SUBJECTS).map(np.array)
sizes, efforts = st.floats(-1, 1), st.floats(-2, 2)
subject = st.integers(0, SUBJECTS - 1)


def weighs(part, base, h, size):
    """Today's effort in every subject, for a learner whose effort would be `base` had nothing gone wrong."""
    return np.array([float(part(np.array([base - h[d]]), np.array([h[d]]), np.array([np.delete(h, d).sum()]), size)[0]) for d in range(SUBJECTS)])


def near(a, b, *parts):
    big = max(1.0, *(float(np.abs(p).max()) for p in parts))
    return bool(np.all(np.abs(np.asarray(a) - np.asarray(b)) <= 64 * np.finfo(float).eps * SUBJECTS * big))


def off(part):
    @QUIET
    @given(st.floats(-12, 12), st.floats(-10, 10), st.floats(-40, 40))
    def t(present, here, elsewhere):
        x = np.array([present])
        assert part(x, np.array([here]), np.array([elsewhere]), float(M.OFF)).tobytes() == x.tobytes()
    t()


def night(part):
    @QUIET
    @given(left, sizes, st.floats(0, 1))
    def t(h, size, kept):
        assert near(weighs(part, 0.0, kept * h, size), kept * weighs(part, 0.0, h, size), h)
    t()


def adds(part):
    @QUIET
    @given(left, left, sizes)
    def t(h, g, size):
        assert near(weighs(part, 0.0, h + g, size), weighs(part, 0.0, h, size) + weighs(part, 0.0, g, size), h, g)
    t()


def two_ways(part):
    @QUIET
    @given(left, efforts, sizes)
    def t(h, base, size):
        carried = np.array([h[d] + size * np.delete(h, d).sum() for d in range(SUBJECTS)])  # a share written into each subject at once
        assert near(weighs(part, base, h, size), base - carried, h, base)
    t()


def all_alike(part):
    @QUIET
    @given(left, efforts, st.permutations(range(SUBJECTS)))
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
        x, z, e = np.array([present]), np.array([0.0]), np.array([elsewhere])
        assert part(x, z, e, size)[0] < present < part(x, z, e, -size)[0]
    t()


HOLDS = {"OFF": off, "NIGHT": night, "ADDS": adds, "TWO WAYS": two_ways, "ALL": all_alike, "OWN MOST": own_most, "SIGN": sign}
WRONG = {  # wrong formulas somebody could write, and the statements that must catch each
    "takes this subject off twice": (lambda p, h, e, s: p - s * (h + e), {"TWO WAYS", "ALL"}),
    "only discouragement, never the extra effort": (lambda p, h, e, s: p - s * np.maximum(e, 0), {"ADDS", "TWO WAYS", "ALL"}),
    "a limit on what gets across": (lambda p, h, e, s: p - s * np.tanh(e), {"NIGHT", "ADDS", "TWO WAYS", "ALL"}),
    "the wrong way round": (lambda p, h, e, s: p + s * e, {"TWO WAYS", "ALL", "SIGN"}),
    "the mean and not the sum": (lambda p, h, e, s: p - s * e / (SUBJECTS - 1), {"TWO WAYS", "ALL"}),
    "a little even at 0": (lambda p, h, e, s: p - (s + 1e-9) * e, {"OFF"}),
    "more than all of it": (lambda p, h, e, s: p - 2 * s * e, {"TWO WAYS", "ALL", "OWN MOST"}),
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


def test_plug_in_the_simulator():
    W.N_LEARNERS = 60
    here, other, hurt = W.TAUGHT[0], W.TAUGHT[1], .8
    seen = {}

    def today(size, planted):
        w = W.build(5)
        w.helpless[:, other] = planted
        w.helpless[:, here] = .3

        def ask(present, **x):
            seen.update(x)
            return M.part(present, **x, size=size)
        with P.plugged_in(W, {"carried-discouragement": ask}):
            return W.effort(w, np.arange(60), here)
    plain = today(0.0, hurt)
    assert np.all(seen["from_here"] == .3) and np.all(seen["from_elsewhere"] == hurt)
    assert plain.tobytes() == today(0.0, 0.0).tobytes(), "the model's own part does carry something over"
    for size in (.5, 1.0, -.5):
        assert near(today(size, hurt), plain - size * hurt, plain), size
    assert W.effort.__name__ == "effort", "a plug was left in"


if __name__ == "__main__":
    os.chdir(ROOT)
    for t in (test_what_always_holds, test_a_wrong_formula_is_caught, test_plug_in_the_simulator):
        t()
        print("PASS", t.__name__, flush=True)
