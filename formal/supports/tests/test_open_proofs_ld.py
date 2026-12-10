"""Open proofs, lesson-attachment and discrimination (OpenProofsLD.lean): every modelling assumption checked on the code.

    cd <repo> && OMP_NUM_THREADS=1 python3 -m pytest formal/supports/tests/test_open_proofs_ld.py -q

Two rivals, each against its current form, run through the real functions in model/world.py (small worlds, few days):

* #316 lesson-attachment / rate-only. The rival is built by constants on the real lessons() path: ENC_FLOOR 1 (every
  lesson encoded), LESSON_PREP 0 (prep ** 0 = 1, world.py lessons), BETA_LAMBDA 0 (half-life KC_HALF). The organiser
  arm is anchor_strength(..., organiser=True) patched in for the lesson call only (lessons() reads the module global
  anchor_strength at call time). Both arms are branches of one world (W.branch copies the rng), so the encoding and
  hybrid draws are common random numbers.
* #319 discrimination / spacing-only. The rival is D1_G 0: confusion as in the form, but no discrimination trained by
  juxtaposed choices, so practice order cannot move it. The harness repeats patterns.il_interleaving's calls (case_lesson
  'tell' on four chess and four typing components, 24 attempts per set, cued = not interleaved, sel_hi 3, fmt 'cr',
  help off, all on one calendar day; test_score with forms 6114 and 6115 one day later) on two branches of one world
  (paired: the same learners blocked and interleaved). patterns.py is not imported (it reads private band files).

Confusion flags are read from the real test_score with the response module stubbed (observed() 1, floor() 0, guesses
scored right), so a wrong answer is exactly a confusion; the rng is reset to one seed in both branches before the test,
so both draw the same uniforms.
"""
from __future__ import annotations

import functools
import os
import sys
import types
from pathlib import Path

import numpy as np
import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=400")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

HYP = settings(max_examples=12, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
_ANCHOR = W.anchor_strength


class consts:
    """Set world.py module constants for a block (they are read at call time; world.py apply_overrides)."""

    def __init__(self, **kv):
        self.kv, self.old = kv, {}

    def __enter__(self):
        for k, v in self.kv.items():
            self.old[k] = getattr(W, k)
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


RATE_ONLY = dict(ENC_FLOOR=1.0, LESSON_PREP=0.0, BETA_LAMBDA=0.0)


@functools.lru_cache(maxsize=None)
def lived(days: int, seed: int = 0):
    w = W.build(seed)
    for _ in range(days):
        W.school_day(w)
    return w


def lesson_arms(w, ks, setting=None, lags=(0,)):
    """theta and half on ks after the lesson (organiser, control), and theta after each lag (decay_to only)."""
    out = {}
    for org in (True, False):
        with consts(**(setting or {})):
            b = W.branch(w)
            th0 = b.theta[:, ks].copy()
            if org:
                W.anchor_strength = functools.partial(_ANCHOR, organiser=True)
            try:
                W.lessons(b, None, ks)
            finally:
                W.anchor_strength = _ANCHOR
            res = {"half": b.half[:, ks].copy(), "th0": th0}
            for lag in lags:
                c = W.branch(b)
                if lag:
                    W.decay_to(c, W.calendar(b.day) + lag)
                res[lag] = c.theta[:, ks].copy()
        out[org] = res
    return out


# ------------------------------------------------------------------------------------------------ #316 lesson-attachment
def test_lesson_reads_anchor_before_stamping_its_own_component():
    """The anchor excludes the lesson's own component (M has a zero diagonal, build) and is read before lessons()
    stamps last_prac (world.py lessons: A at 2593, last_prac at 2609); school_day decays first, then teaches
    (world.py 3438-3439)."""
    w = lived(3)
    assert np.all(np.diag(w.M) == 0) and np.all(w.M >= 0) and np.all(w.theta >= 0)


@HYP
@given(day=st.sampled_from([0, 5, 30]), ks=st.lists(st.integers(0, 4 * W.PER_DOMAIN - 1), min_size=1, max_size=3,
                                                     unique=True))
def test_organiser_anchor_ge(day, ks):
    """anchor_organiser_ge: act = 1 (organiser) never lowers A (world.py anchor_strength 2621-2625)."""
    w = lived(day)
    L = w.limit()
    a0, a1 = W.anchor_strength(w, ks, L), W.anchor_strength(w, ks, L, organiser=True)
    assert np.all(a1 >= a0 - 1e-15)


@HYP
@given(ks=st.lists(st.integers(0, 4 * W.PER_DOMAIN - 1), min_size=1, max_size=2, unique=True))
def test_lesson_crn_monotone_form(ks):
    """lesson_inc_crn_mono / half_mono: with common draws, the organiser arm's theta and half-life are >= the control's
    for every learner, through the wrapped lessons() (R56 and G9 wrappers included, world.py 4725-4726)."""
    w = lived(30)
    a = lesson_arms(w, ks)
    assert np.all(a[True][0] >= a[False][0] - 1e-12)
    assert np.all(a[True]["half"] >= a[False]["half"] - 1e-9)
    assert (a[True][0] - a[False][0]).max() > 0


def test_expected_effect_matches_mixture_multiplier():
    """organiser_effect_eq: on a component with no misconception (no hybrid), the mean organiser effect on the lesson's
    day is raw (1 - G_UNANCHORED)(p_org - p_ctrl), i.e. (m_org / m_ctrl - 1) x control gain with m = p + G_U (1 - p),
    the expected multiplier; not with m = the encoding chance p (encChance_reading_differs)."""
    w = lived(30)
    k = W.comp(W.MATHS, 2)
    assert k not in w.mis_comps
    L = w.limit()
    A0, A1 = (W.anchor_strength(w, [k], L, organiser=o)[:, 0] for o in (False, True))
    p = lambda A: W.ENC_FLOOR + (1 - W.ENC_FLOOR) / (1 + np.exp(-W.ENC_K * (A - W.ENC_MID)))  # world.py 2594
    raw = W.G_LESSON * W.rate(w) * (L[:, k] / L[:, k].mean()) * np.maximum(0, 1 - w.theta[:, k] / L[:, k])  # 2599
    gu = W.G_UNANCHORED
    m0, m1 = p(A0) + gu * (1 - p(A0)), p(A1) + gu * (1 - p(A1))
    pred = (raw * (m1 - m0)).mean()
    diffs = []
    for s in range(6):  # independent encoding draws: reseed both arms alike
        b = W.branch(w)
        b.rng = np.random.default_rng(1000 + s)
        diffs.append((lambda a: (a[True][0] - a[False][0])[:, 0])(lesson_arms(b, [k])))
    d = np.concatenate(diffs)
    se = d.std(ddof=1) / np.sqrt(len(d))
    assert abs(d.mean() - pred) < 4 * se + 1e-6
    wrong = ((p(A1) / p(A0) - 1) * raw * m0).mean()  # the encoding-chance reading of the signature's formula
    assert abs(wrong - pred) > 4 * se


def test_rate_only_ties_without_hybrid():
    """rateOnly_organiser_zero: the rival built by constants gives exactly the same theta and half-life in both arms on a
    component with no misconception, on the day and after 1 and 30 days."""
    w = lived(30)
    k = W.comp(W.MATHS, 2)
    a = lesson_arms(w, [k], RATE_ONLY, lags=(0, 1, 30))
    for lag in (0, 1, 30):
        assert np.array_equal(a[True][lag], a[False][lag])
    assert np.array_equal(a[True]["half"], a[False]["half"]) and np.all(a[True]["half"] == W.KC_HALF)


def test_rate_only_moves_through_the_hybrid_gate():
    """rateOnly_hybrid_separates (CODE DISAGREES WITH THE SIGNATURE): the misconception hybrid draw reads A (world.py
    2602), so on a misconception component the rival as written (every lesson encoded, prep 1, KC_HALF) still gives
    a positive organiser effect unless the hybrid gate is also cut from A."""
    w = lived(30)
    k = W.comp(W.SCIENCE, 1)
    assert k in w.mis_comps
    a = lesson_arms(w, [k], RATE_ONLY)
    d = a[True][0] - a[False][0]
    assert d.min() >= -1e-12 and d.mean() > 0


def test_delay_under_release_memory():
    """g9_excess (CODE DISAGREES WITH 'nearly constant with delay'): under the release G9 (M1) the lesson's gain enters
    the labile trace (world.py 4558; every event sets ret to 1, 4800), so on a never-practised component the organiser
    effect falls to a few per cent in a week; with G9 0 it is nearly constant. The sign never turns."""
    w = lived(30)
    k = W.comp(W.MATHS, 2)
    assert (w.last_prac[:, k] < 0).all()
    a = lesson_arms(w, [k], lags=(0, 1, 7, 30))
    eff = {lag: a[True][lag] - a[False][lag] for lag in (0, 1, 7, 30)}
    assert all(e.min() >= -1e-12 for e in eff.values())
    assert eff[7].mean() < 0.1 * eff[0].mean()
    g0 = lesson_arms(w, [k], {"G9": 0}, lags=(0, 7, 30))
    e0 = {lag: (g0[True][lag] - g0[False][lag]).mean() for lag in (0, 7, 30)}
    assert e0[30] > 0.9 * e0[0]


def test_rate_only_is_not_a_tie_on_lesson_gains():
    """Not a prune candidate: the rival's control-arm lesson gain differs from the form's (prep and the gate), so any
    statistic that reads lesson gains can differ; the organiser contrast is the clean separator."""
    w = lived(30)
    k = W.comp(W.MATHS, 2)
    f, r = lesson_arms(w, [k]), lesson_arms(w, [k], RATE_ONLY)
    assert not np.allclose(f[False][0], r[False][0])


def test_no_registered_harness_calls_the_organiser():
    """No statistic is computed with an organiser: the only caller of anchor_strength(..., organiser=True) in model/
    are discrimination_v2._switch_check (an assertion on an ablation) and checks.py's closed-form anchor case."""
    hits = sorted(p.name for p in MODEL.glob("*.py") if "organiser=True" in p.read_text(errors="ignore"))
    assert hits == ["checks.py", "discrimination_v2.py"]
    assert "organiser" not in (MODEL / "patterns.py").read_text(errors="ignore")


# ------------------------------------------------------------------------------------------------ #319 discrimination
SETS = [(W.CHESS, [W.comp(W.CHESS, q) for q in range(4)]), (W.TYPING, [W.comp(W.TYPING, q) for q in range(4)])]
ILKS = [k for _, ks in SETS for k in ks]


def il_arms(w):
    """patterns.il_interleaving's calls, paired: one branch interleaved (uncued), one blocked (cued)."""
    b0 = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    rng = np.random.default_rng(6113)
    for d, ks in SETS:
        for k in ks:
            W.case_lesson(b0, every, k, "tell")
    seqs = {d: (lambda bl: (bl, rng.permutation(bl)))(np.repeat(ks, 6)) for d, ks in SETS}
    out = {"pre": b0}
    for arm in (True, False):
        b = W.branch(b0)
        for d, ks in SETS:
            seq = seqs[d][1] if arm else seqs[d][0]
            for t in range(len(seq)):
                W.attempt(b, every, d, np.full(len(every), seq[t]), np.full(len(every), -1), help_ok=False,
                          cued=np.full(len(every), not arm), fmt="cr", sel_hi=3, log=False)
        out[arm] = b
    return out


def confusion_flags(b, seed=4242):
    """The real test_score's confusion draw: response stubbed so a wrong answer is exactly a confusion."""
    c = W.branch(b)
    W.decay_to(c, W.calendar(c.day) + 1)
    c.rng = np.random.default_rng(seed)
    stub = types.SimpleNamespace(observed=lambda q, *a, **k: np.ones_like(q), floor=lambda *a, **k: 0.0, CHANCE_MC=1.0)
    keep = W.RSP, W.FIX_GUESS_FLOOR
    W.RSP, W.FIX_GUESS_FLOOR = stub, 0
    try:
        return np.concatenate([~W.test_score(c, d, comps=ks, n_items=40, form=6114 + j, raw=True)[0]
                               for j, (d, ks) in enumerate(SETS)], 1)
    finally:
        W.RSP, W.FIX_GUESS_FLOOR = keep


def test_spacing_is_equated_in_the_harness():
    """All practice is on one calendar day: space() needs a gap >= 1 day (world.py 2210), so no half-life moves in
    either arm, and both arms end with the same last_prac."""
    a = il_arms(lived(0))
    for arm in (True, False):
        assert np.array_equal(a[arm].half[:, ILKS], a["pre"].half[:, ILKS])
    assert np.array_equal(a[True].last_prac[:, ILKS], a[False].last_prac[:, ILKS])


def test_blocked_trains_no_discrimination():
    """cued_no_update / incD1: a cued attempt makes no choice (world.py 3092-3093), so the blocked arm's discrimination
    never moves; the interleaved arm's only rises (3111, 3212). Under the rival (D1_G 0) neither moves."""
    a = il_arms(lived(0))
    assert np.array_equal(a[False].discrim, a["pre"].discrim)
    assert np.all(a[True].discrim >= a[False].discrim) and a[True].discrim.max() > 0
    with consts(D1_G=0.0):
        r = il_arms(lived(0))
    assert np.array_equal(r[True].discrim, r[False].discrim)


@HYP
@given(seed=st.integers(0, 10 ** 6), bump=st.floats(0.01, 3.0))
def test_confusion_flags_antitone_in_discrimination(seed, bump):
    """conf_strictAnti_left / flags_subset on the real test_score: raising discrimination (same draws) only removes
    confusions (world.py 4237-4246)."""
    w = W.branch(lived(0))
    w.discrim[:] = np.random.default_rng(seed).uniform(0, 2, size=w.discrim.shape)
    w2 = W.branch(w)
    w2.discrim += bump
    f1, f2 = confusion_flags(w, seed), confusion_flags(w2, seed)
    assert not (f2 & ~f1).any()


def test_confusion_share_separates():
    """confusionShare_separates / spacingOnly_confusion_tie: with spacing equated and the same draws, the rival's
    blocked and interleaved confusion flags are identical; the form's interleaved flags are a strict subset."""
    a = il_arms(lived(0))
    fi, fb = confusion_flags(a[True]), confusion_flags(a[False])
    assert not (fi & ~fb).any() and fb.mean() - fi.mean() > 0.02
    with consts(D1_G=0.0):
        r = il_arms(lived(0))
        assert np.array_equal(confusion_flags(r[True]), confusion_flags(r[False]))


def il_stats(w):
    """IL1_d1 and IL3_high / IL3_low as patterns.il_interleaving computes them (standardised), on the paired arms."""
    a = il_arms(w)
    acc, per = {}, {}
    for arm in (True, False):
        c = W.branch(a[arm])
        W.decay_to(c, W.calendar(c.day) + 1)
        sc, pc = [], {}
        for j, (d, ks) in enumerate(SETS):
            y, kk = W.test_score(c, d, comps=ks, n_items=40, form=6114 + j, raw=True)
            sc.append(y.mean(1))
            for k in ks:
                m = kk == k
                pc[k] = np.where(m.any(1), (y * m).sum(1) / np.maximum(m.sum(1), 1), np.nan)
        acc[arm], per[arm] = np.mean(sc, 0), pc
    s = np.concatenate([acc[True], acc[False]])
    il1 = (acc[True].mean() - acc[False].mean()) / s.std(ddof=1)
    sims = {k: np.mean(([w.sim[k - 1]] if q else []) + ([w.sim[k]] if q < 3 else [])) for _, ks in SETS
            for q, k in enumerate(ks)}
    med = np.median(list(sims.values()))
    il3 = {}
    for name, grp in (("high", [k for k in sims if sims[k] > med]), ("low", [k for k in sims if sims[k] <= med])):
        vi = np.nanmean(np.column_stack([per[True][k] for k in grp]), 1)
        vb = np.nanmean(np.column_stack([per[False][k] for k in grp]), 1)
        il3[name] = (np.nanmean(vi) - np.nanmean(vb)) / np.nanstd(np.concatenate([vi, vb]), ddof=1)
    return il1, il3["high"], il3["low"]


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_registered_readings(seed):
    """IL1_d1 separates by sign (form > 0, rival < 0; observed, not proved); IL3's ordering (high > low,
    patterns.py 3218) does NOT: the rival passes it through IL_D2's commonality term (d2_effect_grows_with_similarity),
    and fails it once IL_D2 is off too."""
    w = lived(0, seed)
    f1, fh, fl = il_stats(w)
    with consts(D1_G=0.0):
        r1, rh, rl = il_stats(w)
    with consts(D1_G=0.0, IL_D2=0):
        n1, nh, nl = il_stats(w)
    assert f1 > 0 > r1
    assert fh > fl and rh > rl
    assert nh <= nl
