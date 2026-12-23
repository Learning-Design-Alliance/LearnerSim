"""The mnemonic switch (MNEMONIC): its invariants as property tests on the simulator's own code.

    python3 checks/test_mnemonic.py

Needs hypothesis (checks/requirements-spec.txt). Builds worlds of N 120 from seed 0 or 1 (a minute or two in all).
Off-identity is checks/test_mnemonic_identity.py; the fast tier's IDENTITY holds the off run to the release reference.
The invariants, each a test below:

  I2  superset and covered only: on any lesson, a trace is written only for a learner whose mnemonic for that component
      is given and whose lesson the main draw left unencoded, and only on that component's covered items (its practice
      pool); learners the draw encoded are never rescued.
  I3  no map transfer from the lesson: on, with any mnemonic mask, lessons alone leave theta, half, last_prac, fam, span
      and the main stream as off (the trace is not a node of the map). With attempts the trace raises success on covered
      items and theta then differs through the ordinary practice gain (not tested: that is the mechanism's intended route).
  I4  retention: the trace's term lies in [0, MN_C], is non-increasing in the days since it was written, equals
      MN_C (1 + t / MN_HALF)^-1, and with MN_HALF <= h never exceeds MN_C (1 + t / h)^-1.
  I5  step size: a gap taken in one decay_to call or day by day leaves the trace and its term the same.
  I6  saturation: mn_share(A) lies in [0, 1 - ENC_FLOOR] and falls with A above ENC_MID - MN_A / 2; the realised rescue
      rate of unencoded cells matches mn_share(A) / (1 - gate(A)) (binomial, 4 SE).
  I7  a success through the trace resets its clock; a failure does not; the trace is read only through attempt().
"""
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st, HealthCheck

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=120")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []
SET = dict(max_examples=12, deadline=None, suppress_health_check=list(HealthCheck))


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


class on:
    def __init__(self, **kw):
        self.kw = {"MNEMONIC": 1, **kw}

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


def gate(A):
    return W.ENC_FLOOR + (1 - W.ENC_FLOOR) / (1 + np.exp(-W.ENC_K * (A - W.ENC_MID)))


def lesson_pair(seed, mask_seed, p_given):
    """A day-0 lesson off and on (mask of given mnemonics drawn with p_given), plus an all-encoded branch to read which
    lessons the main draw encoded (same draws: encoded iff the gain equals the all-encoded gain)."""
    w = W.build(seed)
    mask = np.random.default_rng(mask_seed).random(w.theta.shape) < p_given
    off, enc, b = W.branch(w), W.branch(w), W.branch(w)
    th0 = w.theta.copy()
    W.lessons(off)
    old = W.ENC_FLOOR
    W.ENC_FLOOR = 1.0
    try:
        W.lessons(enc)
    finally:
        W.ENC_FLOOR = old
    b.mn_given = mask
    with on():
        W.lessons(b)
    return w, mask, off, enc, b, th0


@settings(**SET)
@given(st.integers(0, 1), st.integers(0, 10 ** 6), st.floats(0.0, 1.0))
def t_covered(seed, mask_seed, p_given):
    w, mask, off, enc, b, th0 = lesson_pair(seed, mask_seed, p_given)
    ks = [W.comp(d, 0) for d in W.TAUGHT]
    ok_map = all(np.array_equal(getattr(b, f), getattr(off, f)) for f in ("theta", "half", "last_prac", "fam", "span"))
    ok_map &= repr(b.rng.bit_generator.state) == repr(off.rng.bit_generator.state)
    assert ok_map, "I3: lessons with a mnemonic changed the map or the main stream"
    if getattr(b, "mn_s", None) is None:
        return
    allowed = np.zeros(b.mn_s.shape, bool)
    for k in ks:
        g0, g1 = off.theta[:, k] - th0[:, k], enc.theta[:, k] - th0[:, k]
        unenc = (g1 > 1e-12) & (g0 < 0.5 * g1)
        items = w.practice_items[k, :w.practice_n[k]]
        allowed[np.ix_(mask[:, k] & unenc, items)] = True
    assert not ((b.mn_s > 0) & ~allowed).any(), "I2: a trace outside given, unencoded, covered cells"


@settings(**SET)
@given(st.floats(0.5, 400), st.floats(0.5, 400), st.lists(st.integers(0, 2000), min_size=2, max_size=8))
def t_retention(mn_half, h, ts):
    with on(MN_HALF=mn_half):
        w = W.build(0)
        n_items = w.stab.shape[1]
        w.mn_s, w.mn_t = np.zeros(w.stab.shape), np.zeros(w.stab.shape)
        w.mn_s[0, :] = W.MN_C
        ts = sorted(ts)
        vals = np.array([W.mn_term(w, np.array([0]), np.array([3 % n_items]), t)[0] for t in ts])
        assert ((vals >= 0) & (vals <= W.MN_C + 1e-12)).all(), "I4: term outside [0, MN_C]"
        assert (np.diff(vals) <= 1e-12).all(), "I4: term rose with elapsed time"
        assert np.allclose(vals, W.MN_C / (1 + np.array(ts) / mn_half)), "I4: term is not MN_C (1 + t / MN_HALF)^-1"
        if mn_half <= h:
            assert (vals <= W.MN_C / (1 + np.array(ts) / h) + 1e-12).all(), "I4: retained more than at half-life h"


@settings(**SET)
@given(st.integers(1, 60))
def t_step(gap):
    w, mask, off, enc, b, th0 = lesson_pair(0, 7, 1.0)
    one, daily = W.branch(b), W.branch(b)
    c0 = W.calendar(b.day)
    with on():
        W.decay_to(one, c0 + gap)
        for d in range(1, gap + 1):
            W.decay_to(daily, c0 + d)
        idx = np.arange(b.theta.shape[0])
        it = np.full(len(idx), b.practice_items[W.comp(W.MATHS, 0), 0])
        same = np.array_equal(one.mn_s, daily.mn_s) and np.array_equal(one.mn_t, daily.mn_t) and np.array_equal(
            W.mn_term(one, idx, it, c0 + gap), W.mn_term(daily, idx, it, c0 + gap))
    assert same, "I5: the trace depends on the decay step"


@settings(**SET)
@given(st.floats(-1, 2), st.floats(-1, 2), st.floats(0.05, 2.0))
def t_share(a1, a2, mn_a):
    with on(MN_A=mn_a):
        s1, s2 = W.mn_share(np.array(a1)), W.mn_share(np.array(a2))
        assert 0 <= s1 <= 1 - W.ENC_FLOOR + 1e-12, "I6: share outside [0, 1 - ENC_FLOOR]"
        star = W.ENC_MID - mn_a / 2
        lo, hi = min(a1, a2), max(a1, a2)
        if lo > star and hi - lo > 1e-9:
            assert W.mn_share(np.array(hi)) <= W.mn_share(np.array(lo)) + 1e-12, "I6: share rose with A above A*"


def t_rate():
    W.N_LEARNERS, old_a = 1500, W.MN_A
    W.MN_A = 0.3  # a rate well inside (0, 1): at MN_A 1 and A = 0 nearly every cell is rescued
    try:
        w, mask, off, enc, b, th0 = lesson_pair(0, 1, 1.0)
        k = W.comp(W.MATHS, 0)
        A = W.anchor_strength(w, [k], w.limit())[:, 0]
        p_all = W.mn_share(A) / np.maximum(1 - gate(A), 1e-12)
    finally:
        W.N_LEARNERS, W.MN_A = 120, old_a
    g0, g1 = off.theta[:, k] - th0[:, k], enc.theta[:, k] - th0[:, k]
    unenc = (g1 > 1e-12) & (g0 < 0.5 * g1)
    items = w.practice_items[k, :w.practice_n[k]]
    cells = b.mn_s[np.ix_(unenc, items)] > 0
    p = p_all[unenc]
    want, n = p.mean(), cells.size
    got = cells.mean()
    se = np.sqrt(want * (1 - want) / n)
    return abs(got - want) < 4 * se + 1e-9, f"rescued {got:.4f} against {want:.4f} (SE {se:.4f})"


def t_reset():
    w, mask, off, enc, b, th0 = lesson_pair(0, 3, 1.0)
    k = W.comp(W.MATHS, 0)
    i_, j_ = np.nonzero(b.mn_s > 0)
    sel = np.isin(j_, b.practice_items[k, :b.practice_n[k]])
    i_, j_ = i_[sel], j_[sel]
    first = {}
    for i, j in zip(i_, j_):
        first.setdefault(i, j)
    idx = np.array(sorted(first))
    it = np.array([first[i] for i in idx])
    with on():
        W.decay_to(b, W.calendar(b.day) + 5)
        b.day += 5
        t_before = b.mn_t[idx, it].copy()
        short = W.short_item
        W.short_item = lambda ww, kk, idx=None, _it=it: _it[:len(kk)]
        try:
            y = W.attempt(b, idx, W.MATHS, np.full(len(idx), k), np.full(len(idx), -1), cued=np.full(len(idx), True),
                          fmt="cr", log=False, hints=False, learn=True)
        finally:
            W.short_item = short
    cal = W.calendar(b.day)
    ok = (b.mn_t[idx, it][y] == cal).all() and (b.mn_t[idx, it][~y] == t_before[~y]).all()
    return ok and y.any() and (~y).any(), f"{int(y.sum())} successes reset, {int((~y).sum())} failures kept"


def main():
    for name, fn in (("I2+I3 covered only, no map transfer from the lesson", t_covered), ("I4 retention", t_retention),
                     ("I5 step size", t_step), ("I6 saturation", t_share)):
        try:
            fn()
            check(name, True)
        except AssertionError as e:
            check(name, False, str(e))
    ok, note = t_rate()
    check("I6 realised rescue rate", ok, note)
    ok, note = t_reset()
    check("I7 a success resets the clock, a failure does not", ok, note)
    check("off is the default", W.MNEMONIC == 0)
    bad = [n for n, ok in RESULTS if not ok]
    print(f"MNEMONIC INVARIANTS: {'PASS' if not bad else 'FAIL'} ({len(RESULTS) - len(bad)} of {len(RESULTS)})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
