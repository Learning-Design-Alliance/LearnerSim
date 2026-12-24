"""BLOCK_SLOPE, a slope inside each block of a test that starts again at the next block, and STEM_DEP, questions that share a passage
or stem being alike beyond ability: both 0 (the default) are byte-identical to the code before them, and their invariants hold as
property tests (Hypothesis).

OFF     with both switches off, whatever their sizes and whether or not stems are named, a test gives the earlier world.py's answers
        byte for byte and leaves the same main stream and state (the earlier code is git show of the parent of the commit that added
        the switches; HEAD until it is first committed). On at size 0, and STEM_DEP on with no stems named, the same.
ON      each switch, on at a size above 0, changes the answers of a test (so OFF can fail) and nothing else: no state, no main stream.
PLACE   block_place: every block, a shorter last one too, sums to exactly 0 before the division; the place starts again at each block
        and rises by 1/size a question inside it; block 0 is one block; impossible sizes are refused.
SLOPE   the term is the learner's slope times the place: each block's mean is 0 to rounding, every whole block carries the same term,
        the term doubles with the spread, the slope is the same on every test of a day in a subject, another on another day or
        subject, and its spread over many learners is the one asked for.
STEMS   stem_columns: questions with a label in common share a column, any other has none, and renaming the labels changes nothing.
PAIR    over many learners two questions on one stem carry one effect of the variance asked for (sampling error allowed); questions on
        different stems are uncorrelated; a question that shares its stem with no other has a term of exactly 0; a subject's own size
        is used for that subject alone; the effects return with the same form and differ on fresh questions and on another form.
ANSWERS two answers on one stem agree more than two on neighbouring stems, by more than they do with the switch off.
COPY    the evaluator's own copy of the scoring (workarounds._score) gives test_score's answers at every setting.
    python3 checks/test_block_terms.py
"""
import copy
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL / "evaluator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
import workarounds as WA  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "BLOCK_SLOPE = 0"
NAMES = ("BLOCK_SLOPE", "BLOCK_SLOPE_SD", "BLOCK_ITEMS", "STEM_DEP", "STEM_VAR", "STEM_VAR_BY_SUBJECT")
BASE = {k: getattr(W, k) for k in NAMES}
Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
FEW = settings(Q, max_examples=25)
N, MANY = 300, 40000
MATHS, SCIENCE = W.TAUGHT[0], W.TAUGHT[1]
PAIRS = [i // 2 for i in range(40)]      # questions 1-2, 3-4, ... share a stem
EPS = np.finfo(float).eps
_WORLD = {}


class put:
    """Settings for a block, then restored."""
    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in BASE.items():
            setattr(W, k, v)


class many(put):
    """The draws of many learners: only the terms' own functions are called, never the world's arrays."""
    def __enter__(self):
        W.N_LEARNERS = MANY
        super().__enter__()

    def __exit__(self, *a):
        W.N_LEARNERS = N
        super().__exit__(*a)


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "STEM_DEP" not in src
    tmp = MODEL / "_world_pre_block_terms_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_block_terms", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_block_terms"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def world():
    """One world after twelve school days, built once; every use works on a copy."""
    if not _WORLD:
        W.N_LEARNERS = N
        w = W.build(3)
        for _ in range(12):
            W.school_day(w)
        _WORLD["w"] = w
    return copy.deepcopy(_WORLD["w"])


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out["day"] = w.day
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def sit(M=W, form=77, fmt="cr", d=MATHS, **kw):
    """Answers, and the world's state after the test."""
    w = world()
    y = M.test_score(w, d, n_items=40, form=form, fmt=fmt, raw=True, **kw)[0]
    return np.asarray(y, bool), state(w)


def refused(f, *a):
    try:
        f(*a)
    except ValueError:
        return True
    return False


def test_off():
    assert BASE["BLOCK_SLOPE"] == BASE["STEM_DEP"] == 0
    pre = load_pre()
    pre.N_LEARNERS = N
    for form in (77, None):
        for fmt in ("cr", "mc"):
            y0, s0 = sit(pre, form=form, fmt=fmt)
            for kw, stems in ((dict(BLOCK_SLOPE_SD=2.0, STEM_VAR=4.0, STEM_VAR_BY_SUBJECT=(3.0,)), PAIRS),
                              (dict(BLOCK_SLOPE=1, BLOCK_SLOPE_SD=0.0, STEM_DEP=1, STEM_VAR=0.0, STEM_VAR_BY_SUBJECT=()), PAIRS),
                              (dict(STEM_DEP=1, STEM_VAR=4.0), None), (dict(STEM_DEP=1, STEM_VAR=4.0), list(range(40)))):
                with put(**kw):
                    y, s = sit(form=form, fmt=fmt, stems=stems)
                assert np.array_equal(y, y0) and s == s0, (form, fmt, kw, stems is None)


def test_on():
    for form in (77, None):
        y0, s0 = sit(form=form)
        for kw in (dict(BLOCK_SLOPE=1, BLOCK_SLOPE_SD=1.5), dict(STEM_DEP=1, STEM_VAR=4.0)):
            with put(**kw):
                y, s = sit(form=form, stems=PAIRS)
            assert not np.array_equal(y, y0), (form, kw, "the switch changed nothing")
            assert s == s0, (form, kw)
    with put(BLOCK_SLOPE=1, BLOCK_SLOPE_SD=1.5):    # a sitting dated to another day takes that day's slope
        old, W.OCC_SD = W.OCC_SD, 0.0               # the occasion draw moves with the day too
        try:
            day = W.calendar(world().day)
            y = [sit(occ_cal=c)[0] for c in (None, day, day + 1)]
        finally:
            W.OCC_SD = old
    assert np.array_equal(y[0], y[1]) and not np.array_equal(y[0], y[2])


def test_place():
    @Q
    @given(st.integers(1, 80), st.integers(0, 90))
    def t(n, block):
        x, size = W.block_place(n, block), block or n
        assert x.shape == (n,) and np.abs(x).max() < .5
        for a in range(0, n, size):
            b = np.arange(a, min(a + size, n))
            half = b - (b[0] + b[-1]) / 2.0
            assert half.sum() == 0.0 and np.array_equal(x[b], half / size)
            assert len(b) < size or np.array_equal(x[b], x[:size])
            assert len(b) == 1 or np.allclose(np.diff(x[b]), 1 / size, rtol=0, atol=2 * EPS)
    t()
    assert np.array_equal(W.block_place(4, 2), [-.25, .25, -.25, .25]) and np.array_equal(W.block_place(3, 0), [-1 / 3, 0, 1 / 3])
    assert all(refused(W.block_place, *a) for a in ((0, 5), (5, -1), (5, 2.5), (5, float("nan"))))


def test_slope():
    w = world()

    @FEW
    @given(st.floats(.01, 5), st.integers(2, 60), st.integers(0, 20), st.sampled_from([MATHS, SCIENCE]))
    def t(sd, n, block, d):
        size = block or n
        with put(BLOCK_SLOPE_SD=sd, BLOCK_ITEMS=block):
            e, s = W.block_slope_eta(w, d, n), W.block_slope(w, d, W.calendar(w.day))
        for a in range(0, n, size):
            b = e[:, a:a + size]
            assert (np.abs(b.sum(1)) <= b.shape[1] * EPS * np.abs(s)).all()
            assert b.shape[1] < size or np.array_equal(b, e[:, :size])
        if size > 1:
            assert (np.sign(e[:, 1] - e[:, 0]) == np.sign(s)).all()
        with put(BLOCK_SLOPE_SD=2 * sd, BLOCK_ITEMS=block):
            assert np.array_equal(W.block_slope_eta(w, d, n), 2 * e)
    t()
    with put(BLOCK_SLOPE_SD=1.0, BLOCK_ITEMS=12):
        day = W.calendar(w.day)
        a = W.block_slope(w, MATHS, day)
        assert np.array_equal(a, W.block_slope(w, MATHS, day))
        assert np.array_equal(W.block_slope_eta(w, MATHS, 12, day + 1), W.block_slope(w, MATHS, day + 1)[:, None] * W.block_place(12, 12))
        for other in (W.block_slope(w, SCIENCE, day), W.block_slope(w, MATHS, day + 1)):
            assert abs(np.corrcoef(a, other)[0, 1]) < 4 / np.sqrt(N)
    with many(BLOCK_SLOPE_SD=.7):
        x = W.block_slope(w, MATHS, 5)
        assert abs(x.std() / .7 - 1) < 4 / np.sqrt(2 * MANY) and abs(x.mean()) < 4 * .7 / np.sqrt(MANY)
    for bad in (-.1, float("nan"), float("inf")):
        with put(BLOCK_SLOPE_SD=bad):
            assert refused(W.block_slope, w, MATHS, 5)


def test_stems():
    @Q
    @given(st.lists(st.one_of(st.none(), st.integers(-2, 6)), min_size=1, max_size=30), st.permutations(list(range(7))))
    def t(lab, perm):
        c = W.stem_columns(lab, len(lab))
        named = [x is not None and x >= 0 for x in lab]
        for i in range(len(lab)):
            mates = [j for j in range(len(lab)) if j != i and named[i] and lab[j] == lab[i]]
            assert (c[i] >= 0) == bool(mates)
            assert all((c[j] == c[i] and c[i] >= 0) == (j in mates) for j in range(len(lab)) if j != i)
        assert sorted(set(c[c >= 0])) == list(range(c.max() + 1))
        renamed = ["s%d" % perm[x] if ok else None for x, ok in zip(lab, named)]
        assert np.array_equal(W.stem_columns(renamed, len(lab)), c)
    t()
    assert refused(W.stem_columns, [0, 0, 1], 4)


def test_pair():
    w = world()
    stems = [0, 0, 1, 1, 1, 2, None, -1]     # a pair, a set of three, a stem of its own, two with none

    @FEW
    @given(st.floats(.05, 6), st.integers(0, 10 ** 6))
    def t(v, form):
        with many(STEM_VAR=v):
            e = W.stem_eta(w, MATHS, stems, 8, form)
        assert np.array_equal(e[:, 0], e[:, 1]) and np.array_equal(e[:, 2], e[:, 3]) and np.array_equal(e[:, 2], e[:, 4])
        assert not e[:, 5:].any()
        for j in (0, 2):    # 5 standard errors: 25 examples of two stems
            assert abs(e[:, j].mean()) < 5 * np.sqrt(v / MANY) and abs(np.mean(e[:, j] * e[:, j + 1]) / v - 1) < 5 * np.sqrt(2 / MANY)
        assert abs(np.corrcoef(e[:, 0], e[:, 2])[0, 1]) < 5 / np.sqrt(MANY)
    t()
    with put(STEM_VAR=1.0, STEM_VAR_BY_SUBJECT=(4.0,)):
        assert MATHS == 0 and W.stem_var(MATHS) == 4.0 and W.stem_var(SCIENCE) == 1.0
        a = W.stem_eta(w, MATHS, stems, 8, 5)
        assert np.array_equal(a, W.stem_eta(world(), MATHS, stems, 8, 5))
        for b in (W.stem_eta(w, MATHS, stems, 8, 6), W.stem_eta(w, SCIENCE, stems, 8, 5)):
            assert abs(np.corrcoef(a[:, 0], b[:, 0])[0, 1]) < 4 / np.sqrt(N)
        f1, f2 = (W.stem_eta(w, MATHS, stems, 8) for _ in range(2))
        assert abs(np.corrcoef(f1[:, 0], f2[:, 0])[0, 1]) < 4 / np.sqrt(N)
        assert np.array_equal(f1, W.stem_eta(world(), MATHS, stems, 8))
    for kw in (dict(STEM_VAR=-1.0), dict(STEM_VAR=float("nan")), dict(STEM_VAR_BY_SUBJECT=(-1.0,))):
        with put(**kw):
            assert refused(W.stem_var, MATHS)


def test_answers():
    def excess(y, i, j):
        """The mean covariance of two answers over learners, beyond each question's share right."""
        y = y - y.mean(0)
        return float(np.mean(y[:, i] * y[:, j]))
    i = np.arange(0, 38, 2)
    gap = []
    for kw in ({}, dict(STEM_DEP=1, STEM_VAR=6.0)):
        with put(**kw):
            y = sit(stems=PAIRS)[0].astype(float)
        gap.append(excess(y, i, i + 1) - excess(y, i + 1, i + 2))
    assert gap[1] > gap[0] + .02, gap


def test_copy():
    ks = [int(W.comp(MATHS, q)) for q in range(2)]
    for kw in ({}, dict(BLOCK_SLOPE=1, BLOCK_SLOPE_SD=1.5, BLOCK_ITEMS=10), dict(STEM_DEP=1, STEM_VAR=4.0),
               dict(BLOCK_SLOPE=1, BLOCK_SLOPE_SD=1.0, STEM_DEP=1, STEM_VAR=1.0, STEM_VAR_BY_SUBJECT=(5.0,))):
        for stems in (None, PAIRS):
            with put(**kw):
                a = W.test_score(world(), MATHS, n_items=40, form=9101, comps=ks, stems=stems)
                b = WA.test_score_form_reference(W, world(), MATHS, ks, stems=stems)
            assert np.array_equal(a, b), (kw, stems is None)


TESTS = [test_off, test_on, test_place, test_slope, test_stems, test_pair, test_answers, test_copy]

if __name__ == "__main__":
    for t_ in TESTS:
        t_()
        print("PASS", t_.__name__)
