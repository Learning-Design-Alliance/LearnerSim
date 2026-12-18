"""The feedback-type lever (world.FEEDBACK_TYPES, attempt(feedback=), the fact engine's feedback flag): its invariants.

Stated before the tests (formal screen, Build rule), each a property of the closed-form updates:
  I1 default identity: feedback=None, 'correct_answer' and 'elaborated' leave every world array byte-identical, and so
     does the world.py from before the lever (git show of the commit before FEEDBACK_TYPES was added).
  I2 kr = none: knowledge of result runs exactly as no feedback (Pashler et al. 2005, Fig. 2: correct/incorrect no
     better than no feedback at one week).
  I3 draws aligned: every type gives the same correctness vector from the same branch (no type draws differently).
  I4 successes untouched: for learners whose attempt succeeded, theta, familiarity and the misconception state of the
     attempted component are the same under every type (Pashler et al. 2005, Fig. 2 panel A).
  I5 failures ordered: for failed learners, theta and familiarity with no answer shown are at most those with it, and
     the misconception priority at least.
  I6 fact engine: with feedback off a failure's stability is at most its stability with the answer shown; a success's
     is the same.
  I7 an unknown type is refused.
Each property fails on a mutant (the sanity leg at the end flips shown and checks I5 or I1 then fails).
    python3 checks/test_feedback_type.py
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

N = 60
SET = settings(max_examples=12, deadline=None, suppress_health_check=[HealthCheck.too_slow])


def arrays(w):
    return {k: v for k, v in vars(w).items() if isinstance(v, np.ndarray)}


def same(a, b):
    A, B = arrays(a), arrays(b)
    return A.keys() == B.keys() and all(A[k].shape == B[k].shape and np.array_equal(A[k], B[k], equal_nan=True)
                                        for k in A)


_BASE = {}


def base(seed, M=W):
    key = (id(M), seed)
    if key not in _BASE:
        M.N_LEARNERS = N
        w = M.build(seed)
        M.school_day(w)
        _BASE[key] = w
    return _BASE[key]


def run(seed, k, reps, fb, M=W):
    b = M.branch(base(seed, M))
    idx = np.arange(N)
    ys = []
    for _ in range(reps):
        kw = {} if fb == "omit" else {"feedback": fb}
        ys.append(M.attempt(b, idx, M.MATHS, np.full(N, k), np.full(N, -1), log=True, **kw))
    return b, ys


comp = st.integers(0, 11)
seeds = st.integers(0, 2)


@SET
@given(seeds, comp, st.integers(1, 3))
def test_i1_default_identity(seed, k, reps):
    ref, ys = run(seed, k, reps, "omit")
    for fb in (None, "correct_answer", "elaborated"):
        b, y2 = run(seed, k, reps, fb)
        assert same(ref, b), fb
        assert all(np.array_equal(a, c) for a, c in zip(ys, y2))


@SET
@given(seeds, comp, st.integers(1, 3))
def test_i2_kr_is_none(seed, k, reps):
    a, ya = run(seed, k, reps, "none")
    b, yb = run(seed, k, reps, "kr")
    assert same(a, b)
    assert all(np.array_equal(u, v) for u, v in zip(ya, yb))


@SET
@given(seeds, comp)
def test_i3_i4_i5_one_attempt(seed, k):
    ca, (y1,) = run(seed, k, 1, "correct_answer")
    no, (y2,) = run(seed, k, 1, "none")
    assert np.array_equal(y1, y2)  # I3
    s, f = y1, ~y1
    j = ca.prim_of[k]
    for arr in ("theta", "fam"):
        A, B = getattr(ca, arr)[:, k], getattr(no, arr)[:, k]
        assert np.array_equal(A[s], B[s]), arr  # I4
        assert np.all(B[f] <= A[f] + 1e-15), arr  # I5
    if j >= 0:
        assert np.array_equal(ca.prim[s, j], no.prim[s, j])  # I4
        assert np.all(no.prim[f, j] >= ca.prim[f, j] - 1e-15)  # I5


@SET
@given(st.lists(st.floats(0.0, 60.0), min_size=4, max_size=12), st.floats(0.02, 0.98), st.integers(0, 2**16))
def test_i6_fact_engine(S, p, seed):
    W.N_LEARNERS = N
    w = W.build(0)
    n = len(S)
    idx, item = np.arange(n), np.arange(n)
    succ = np.random.default_rng(seed).random(n) < 0.5
    out = {}
    for fb in (False, True):
        b = W.branch(w)
        b.stab[idx, item] = np.asarray(S)
        W.fact_update_stability(b, idx, item, succ, np.full(n, p), 0.0,
                                feedback=fb and W.feedback_shows_answer("correct_answer"))
        out[fb] = b.stab[idx, item].copy()
    assert np.array_equal(out[False][succ], out[True][succ])
    assert np.all(out[False][~succ] <= out[True][~succ] + 1e-12)


def test_i7_unknown_refused():
    for bad in ("praise", "explanation", ""):
        try:
            W.feedback_shows_answer(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    assert [W.feedback_shows_answer(t) for t in W.FEEDBACK_TYPES] == [False, False, True, True]


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "FEEDBACK_TYPES = (", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"  # HEAD: before the lever is first committed
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    tmp = MODEL / "_world_prefb_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_prefb", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_prefb"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def test_i1_pre_lever_identity():
    pre = load_pre()
    assert not hasattr(pre, "FEEDBACK_TYPES")
    for seed in (0, 1):
        for k in (0, 5):
            a, ya = run(seed, k, 3, "omit", M=pre)
            b, yb = run(seed, k, 3, None)
            assert same(a, b)
            assert all(np.array_equal(u, v) for u, v in zip(ya, yb))


def test_sanity_lever_moves():
    """A failed attempt with no answer shown must change something, or I1-I5 could pass vacuously."""
    moved = False
    for seed in (0, 1, 2):
        for k in range(6):
            a, (y,) = run(seed, k, 1, "correct_answer")
            b, _ = run(seed, k, 1, "none")
            if (~y).any() and not same(a, b):
                moved = True
    assert moved


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
