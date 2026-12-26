"""The feedback-type lever (world.FEEDBACK_TYPES, attempt(feedback=), the fact engine's feedback flag): its invariants.

Stated before the tests (formal screen, Build rule), each a property of the closed-form updates:
  I1 default identity: feedback=None, 'correct_answer' and 'elaborated' leave every world array byte-identical, and so
     does the world.py from before the lever (git show of the commit before FEEDBACK_TYPES was added).
  I2 kr = none: knowledge of result runs exactly as no feedback. This checks what the code does. Its source is on
     recalled facts (Pashler et al. 2005, Fig. 2: correct/incorrect no better than no feedback at one week); for skills
     no size is known, so the equality is not a finding of no difference there.
  I3 draws aligned: every type gives the same correctness vector from the same branch (no type draws differently).
  I4 successes untouched: for learners whose attempt succeeded, theta, familiarity and the misconception state of the
     attempted component are the same under every type (Pashler et al. 2005, Fig. 2 panel A).
  I5 failures ordered: for failed learners, theta and familiarity with no answer shown are at most those with it, and
     the misconception priority at least.
  I6 fact engine, the day's first graded attempt: with feedback off a failure's stability is at most its stability with
     the answer shown; a success's is the same.
  I6b fact engine, a later graded attempt the same day (found by a design search over the worked briefs): the
     order in I6 holds in the release base (R401_SDF 3, D0082) and whenever both failures take one rule (R401_SDF 0
     or 1). Under form 2 (D0029's base) the failure with the answer shown takes FSRS-6's same-day Again rule,
     max(.001, .355 S^.934), and the one without keeps the engine's S x .5, so for S >= .01 the order REVERSES: the
     evaluator hole feedback-same-day-reversal, closed by D0082. The form-2 leg stays as the record of its route.
  I8 cumulative, a list of 20 facts studied once then graded (the evaluator's run_facts sequence), expected recall 30
     days after day 14: with the answer shown it is at least without it on every seed and dose in the release base and
     under R401_SDF 1. Under form 2 a day of two or more graded rounds reversed it (kept as a leg, at a massed dose of 12
     rounds and in the world without the short boost under spacing). This is the direction Pashler et al. 2005 Fig. 2
     reports.
  I9 form 3 (R401_SDF 3, diag/row401sdf3_shown.py): a same-day failure with the answer shown is at least the one without
     it, and equals max(.001, .355 S^.934, S x FAIL_FRAC) exactly (the FSRS rule floored at the unshown failure).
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

sys.path.insert(0, str(ROOT / "checks"))
from earlier_defaults import BEFORE_D0085, set_before_d0085  # noqa: E402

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


def _same_day_failure(S, p, form, shown):
    W.N_LEARNERS = N
    b = W.branch(base(0))
    n = len(S)
    idx, item = np.arange(n), np.arange(n)
    b.stab[idx, item] = np.asarray(S)
    b.r401_grev[idx, item] = 0.0  # a graded review of the item earlier on day 0: the rule's "same day" (R401_SD 3)
    old = W.R401_SDF
    W.R401_SDF = form
    try:
        W.fact_update_stability(b, idx, item, np.zeros(n, bool), np.full(n, p), 0.0, feedback=shown)
    finally:
        W.R401_SDF = old
    return b.stab[idx, item].astype(float)


@SET
@given(st.lists(st.floats(0.01, 60.0), min_size=4, max_size=12), st.floats(0.02, 0.98))
def test_i6b_same_day(S, p):
    assert W.R401_SD == 3 and W.R401_SDF == 3 and W.FACT_FIX_SHOWN == 1  # the release base this test describes (D0082)
    for form in (0, 1, 3):
        assert np.all(_same_day_failure(S, p, form, False) <= _same_day_failure(S, p, form, True) + 1e-6), form
    no, yes = _same_day_failure(S, p, 2, False), _same_day_failure(S, p, 2, True)
    assert np.allclose(no, np.float32(np.asarray(S) * W.FAIL_FRAC), rtol=1e-6)
    assert np.all(yes < no), "form 2 no longer reverses the order: the record of the closed hole is wrong"


@SET
@given(st.lists(st.floats(0.001, 60.0), min_size=4, max_size=12), st.floats(0.02, 0.98))
def test_i9_form3_floor(S, p):
    no, yes = _same_day_failure(S, p, 3, False), _same_day_failure(S, p, 3, True)
    assert np.all(yes >= no), "form 3: a same-day failure with the answer below the one without"
    s = np.asarray(S, float)
    fsrs = np.exp(W.R401_SD_W17 * (W.R401_SD_W18 - 2.0)) * s ** (1 - W.R401_SD_W19)
    want = np.float32(np.maximum(np.maximum(W.R401_SDF_SMIN, fsrs), s * W.FAIL_FRAC))
    assert np.allclose(yes, want, rtol=1e-6) and np.allclose(no, np.float32(s * W.FAIL_FRAC), rtol=1e-6)
    assert np.all(_same_day_failure(S, p, 2, True) <= yes + 1e-6)  # form 3 never below form 2


MASSED = [(0, 12)]
SPACED = [(0, 3), (2, 3), (7, 3), (14, 3)]


def recall_30(seed, days, shown, form=None, fast=True):
    """run_facts' sequence on one world: study the list on day 0, graded rounds per (day, rounds), recall at day 44.
    form None: the release base's R401_SDF."""
    import patterns as P
    W.N_LEARNERS = N
    old = (W.R401_SDF, W.MEM_FAST)
    W.R401_SDF, W.MEM_FAST = (W.R401_SDF if form is None else form), (W.MEM_FAST if fast else 0.0)
    try:
        b = W.branch(base(seed))
        every, items, _, rp = P._facts(b, W.comp(W.TYPING, 3), 2.0, 7701)
        c0 = W.calendar(b.day)
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), c0, study=True)
        W.stamp_seen(b, every, items, c0)
        for d, k in days:
            for _ in range(k):
                pr = rp(c0 + d)
                y = b.rng.random(len(pr)) < pr
                W.fact_update_stability(b, every, items, y, pr, c0 + d, feedback=shown)
                W.stamp_seen(b, every, items, c0 + d)
        return float(rp(c0 + 44).mean())
    finally:
        W.R401_SDF, W.MEM_FAST = old


@SET
@given(seeds, st.integers(1, 12), st.booleans(), st.booleans())
def test_i8_cumulative_direction(seed, k, spaced, fast):
    days = [(d, max(1, k // 4)) for d in (0, 2, 7, 14)] if spaced else [(0, k)]
    one_a_day = [(d, 1) for d, _ in days]
    assert recall_30(seed, one_a_day, True, 2, fast) >= recall_30(seed, one_a_day, False, 2, fast)
    for form in (None, 1):  # the release base (form 3, D0082) and form 1, at any dose
        assert recall_30(seed, days, True, form, fast) >= recall_30(seed, days, False, form, fast), form


def test_i8_form2_reversal_and_base_order():
    for seed in (0, 1, 2):
        for days, fast in ((MASSED, True), (MASSED, False), (SPACED, False)):
            assert recall_30(seed, days, True, 2, fast) < recall_30(seed, days, False, 2, fast), \
                "form 2 no longer reverses the order: the record of the closed hole is wrong"
            assert recall_30(seed, days, True, fast=fast) >= recall_30(seed, days, False, fast=fast), \
                "the release base reverses the order: hole feedback-same-day-reversal is open again"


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
    now = {k: getattr(W, k) for k in BEFORE_D0085}
    set_before_d0085(W)  # D0085: the pre-lever code has the six base values before their move
    _BASE.clear()        # worlds built at today's values
    try:
        compare_with(pre)
    finally:
        for k, v in now.items():
            setattr(W, k, v)
        _BASE.clear()


def compare_with(pre):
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
