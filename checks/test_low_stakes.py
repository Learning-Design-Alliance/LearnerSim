"""LOW_STAKES, less effort on a test that does not count: 0 (the default) is byte-identical to the code before the switch, and
its invariants hold as property tests (Hypothesis).

OFF     with the switch off, a test gives the pre-switch world.py's answers byte for byte, whether or not it counts, and leaves the
        same main stream (the earlier code is git show of the parent of the commit that added the switch; HEAD until it is first
        committed). On, a test that does not count differs (the comparison can fail).
COUNTS  with the switch on, a test that counts is the switch-off test byte for byte. No test, counting or not, moves any state or
        the main stream differently from the switch-off test.
LOSS    lower_effort: a learner whose uniform is below LOW_STOP loses far more than the guessing threshold can absorb, any other
        loses exactly LOW_EASE; values outside [0, 1], or a negative LOW_EASE, are refused.
STOP    those who barely try are LOW_STOP of the learners (4 standard errors), the same ones on every test of a day, others on
        another day; they score at chance (nothing right on constructed answers) and everybody else's answers do not move.
EASE    with LOW_STOP 0, a larger LOW_EASE never raises a learner's score on the same questions and draws (fixed form, no
        learner left out), and lowers the mean.
COPY    the evaluator's own copy of the scoring (workarounds._score) gives test_score's answers at every setting.
    python3 checks/test_low_stakes.py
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

LINE = "LOW_STAKES = 0"
NAMES = ("LOW_STAKES", "LOW_STOP", "LOW_EASE")
BASE = {k: getattr(W, k) for k in NAMES}
Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
FEW = settings(Q, max_examples=12)
N = 400
_WORLD = {}


class put:
    """The switch's constants set for a block, then restored."""
    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in BASE.items():
            setattr(W, k, v)


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "LOW_STOP" not in src
    tmp = MODEL / "_world_pre_low_stakes_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_low_stakes", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_low_stakes"] = m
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


def sit(M=W, w=None, form=77, fmt="cr", **kw):
    """Answers, and the world's state after the test."""
    w = world() if w is None else w
    y = M.test_score(w, M.TAUGHT[0], n_items=40, form=form, fmt=fmt, raw=True, **kw)[0]
    return np.asarray(y, bool), state(w)


def test_off():
    assert BASE["LOW_STAKES"] == 0
    pre = load_pre()
    pre.N_LEARNERS = N
    for form in (77, None):
        for fmt in ("cr", "mc"):
            y0, s0 = sit(pre, form=form, fmt=fmt)
            for counts in (True, False):
                y, s = sit(form=form, fmt=fmt, counts=counts)
                assert np.array_equal(y, y0) and s == s0, (form, fmt, counts)
    with put(LOW_STAKES=1, LOW_STOP=.5):
        assert not np.array_equal(sit(counts=False)[0], sit(pre)[0]), "the switch changed nothing: the comparison cannot fail"


def test_counts():
    y0, s0 = sit()
    with put(LOW_STAKES=1, LOW_STOP=.5, LOW_EASE=1.0):
        y, s = sit(counts=True)
        assert np.array_equal(y, y0) and s == s0
        y, s = sit(counts=False)
        assert not np.array_equal(y, y0) and s == s0


def test_loss():
    unit = st.floats(0, 1)

    @Q
    @given(st.lists(unit, min_size=1, max_size=20), unit, st.floats(0, 5))
    def t(u, stop, ease):
        x = W.lower_effort(np.array(u), stop, ease)
        assert [v == ease if a >= stop else v > 500 for a, v in zip(u, x)] == [True] * len(u)
    t()
    for stop, ease in ((-.01, 0), (1.01, 0), (float("nan"), 0), (.1, -.01), (.1, float("nan"))):
        try:
            W.lower_effort(np.array([.5]), stop, ease)
        except ValueError:
            continue
        raise AssertionError(f"LOW_STOP {stop}, LOW_EASE {ease} was accepted")


def test_stop():
    with put(LOW_STAKES=1, LOW_STOP=.2, LOW_EASE=0.0):
        w = world()
        out = W.low_stakes_effort(w) > 0
        assert abs(out.mean() - .2) <= 4 * np.sqrt(.2 * .8 / N) and out.any()
        for form in (77, 78):
            y0, y = sit(form=form)[0], sit(form=form, counts=False)[0]
            assert not y[out].any() and y0[out].any() and np.array_equal(y[~out], y0[~out])
        mc = sit(fmt="mc", counts=False)[0][out].mean()
        n = out.sum() * 40
        assert abs(mc - .25) <= 4 * np.sqrt(.25 * .75 / n), mc
        w.day += 1
        other = W.low_stakes_effort(w) > 0
        assert not np.array_equal(out, other)


def test_ease():
    @FEW
    @given(st.floats(0, 2), st.floats(0, 2))
    def t(a, b):
        a, b = sorted((a, b))
        y = []
        for e in (a, b):
            with put(LOW_STAKES=1, LOW_STOP=0.0, LOW_EASE=e):
                y.append(sit(counts=False)[0])
        assert (y[1] <= y[0]).all()
    t()
    with put(LOW_STAKES=1, LOW_STOP=0.0, LOW_EASE=1.0):
        assert sit(counts=False)[0].mean() < sit()[0].mean()


def test_copy():
    ks = [int(W.comp(W.TAUGHT[0], q)) for q in range(2)]
    for kw in ({}, dict(LOW_STAKES=1, LOW_STOP=.3), dict(LOW_STAKES=1, LOW_STOP=0.0, LOW_EASE=.7)):
        for counts in (True, False):
            with put(**kw):
                a = W.test_score(world(), W.TAUGHT[0], n_items=40, form=9101, comps=ks, counts=counts)
                b = WA.test_score_form_reference(W, world(), W.TAUGHT[0], ks, counts=counts)
            assert np.array_equal(a, b), (kw, counts)


TESTS = [test_off, test_counts, test_loss, test_stop, test_ease, test_copy]

if __name__ == "__main__":
    for t_ in TESTS:
        t_()
        print("PASS", t_.__name__)
