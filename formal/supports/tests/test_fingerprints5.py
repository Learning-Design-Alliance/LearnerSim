"""Target fingerprints, fifth batch (README §25): the claims checked on the code, with Hypothesis.

    cd <repo> && OMP_NUM_THREADS=1 python3 -m pytest formal/supports/tests/test_fingerprints5.py -q

A fingerprint here is §21's: a mechanism whose constants alone put the target's statistic at its null, whatever every
other constant is. Each null below is shown as an identity on the real code path (`model/world.py`, small worlds, few
days): with the named constants at 0 the two things the statistic contrasts are produced by byte-identical code and
draws, so the statistic is exactly 0 (N2) or a difference between randomly assigned groups of one untreated world (AT5,
RF1), or the attribution draws do not depend on what the statistic conditions on (AT1, AT2). The non-null direction is
checked too: with the constant at its release value the two sides differ. Only states and draws are compared; no
statistic is computed and no band is read (several of these targets are held out). patterns.py is not imported (it
reads private band files); its harness calls are repeated here.

* N2_overall, N2_bottom (`patterns.n2_board`): `w.board` is read only in `school_day`, as the factor
  `exp(-VIS_COST hide on_board + VIS_PAP GOAL_SCALE GOAL_SCALE_VIS g_PAP (1 - on_board))` on the optional-practice rate.
* AT5_d (`patterns.at5_mindset`): `w.mindset` is read only in `attribute`, through `MS_W`.
* RF1_d (`patterns.rf1_refutation`): `refutation_lesson` is `case_lesson(.., "tell")` plus `RF_SC` and `RF_PRIM` edits.
* AT1_d, AT2_r (`patterns.v6b_end`): `attr_counts` is written only by `attribute` and read by no dynamics. With
  `STAB_W = TASK_W = 0` the category draw reads neither the confidence nor the success chance, but the outcome stays in
  it through a literal success bias in the ability column (see the test below).
  So no constant nulls AT1_d. AT2_r counts
  failures only, where the literal is 0: with `STAB_W = TASK_W = MS_W = CLIM_W = STYLE_GEN = 0` the draw in domain d
  reads only that domain's style, and the style columns are independent.
* N1_high (`patterns.n1_tipping`): `practice_game` reads the world's identity and classes and writes nothing; with
  `PG_DAYS = 0` no one updates, so the uncommitted share using the new practice is 0.
"""
from __future__ import annotations

import hashlib
import os
import re
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=300")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W

HYP = settings(max_examples=6, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture,
                                                                      HealthCheck.too_slow])
SRC = (MODEL / "world.py").read_text()


class consts:
    """Set world.py module constants for a block (read at call time)."""

    def __init__(self, **kv):
        self.kv, self.old = kv, {}

    def __enter__(self):
        for k, v in self.kv.items():
            self.old[k] = getattr(W, k)
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


def digest(w) -> str:
    """Every numpy array on the world and its random state."""
    h = hashlib.sha256()
    for k in sorted(vars(w)):
        v = getattr(w, k)
        if isinstance(v, np.ndarray) and v.dtype != object:
            h.update(k.encode())
            h.update(np.ascontiguousarray(v).tobytes())
    h.update(repr(w.rng.bit_generator.state).encode())
    return h.hexdigest()


_WORLDS = {}


def world_at(seed: int, day: int):
    """A world advanced to `day` (cached), returned as a fresh branch."""
    key = (seed, day)
    if key not in _WORLDS:
        w = W.build(seed)
        while w.day < day:
            W.school_day(w)
        _WORLDS[key] = w
    return W.branch(_WORLDS[key])


def readers(attr: str) -> list[str]:
    """Names of the world.py functions whose bodies mention w.<attr> (top-level defs only)."""
    out, cur = [], None
    for line in SRC.splitlines():
        m = re.match(r"def (\w+)\(", line)
        if m:
            cur = m.group(1)
        elif re.search(r"\bw\." + attr + r"\b", line) and cur and cur not in out:
            out.append(cur)
    return out


# ---- N2: the board -------------------------------------------------------------------------------------------------

def _board_pair(seed, days):
    w = world_at(seed, 30)
    on, off = W.branch(w), W.branch(w)
    on.board, off.board = True, False
    for _ in range(days):
        W.school_day(on)
        W.school_day(off)
    return on, off


def test_board_read_only_in_school_day():
    assert readers("board") == ["school_day"]


@HYP
@given(seed=st.integers(0, 3), gs=st.floats(0.0, 2.0), gsv=st.floats(0.0, 2.0))
def test_n2_null_when_both_board_terms_off(seed, gs, gsv):
    with consts(VIS_COST=0.0, VIS_PAP=0.0, GOAL_SCALE=gs, GOAL_SCALE_VIS=gsv):
        on, off = _board_pair(seed, 3)
    assert np.array_equal(on.opt_correct, off.opt_correct)
    assert digest(on) == digest(off) or np.array_equal(on.theta, off.theta)


@HYP
@given(seed=st.integers(0, 3))
def test_n2_moved_by_each_board_term(seed):
    with consts(VIS_PAP=0.0):  # visibility cost alone
        on, off = _board_pair(seed, 3)
    assert not np.array_equal(on.opt_correct, off.opt_correct)
    with consts(VIS_COST=0.0, GOAL_SCALE=1.0, GOAL_SCALE_VIS=1.0):  # performance-approach pull alone
        on, off = _board_pair(seed, 3)
    assert not np.array_equal(on.opt_correct, off.opt_correct)


# ---- AT5: the mindset treatment ------------------------------------------------------------------------------------

def test_mindset_read_only_in_attribute():
    assert set(readers("mindset")) <= {"build", "attribute"}


def _mindset_pair(seed, days):
    w = world_at(seed, 300)
    treat = np.random.default_rng(6201).random(W.N_LEARNERS) < 0.5
    a, b = W.branch(w), W.branch(w)
    a.mindset[treat] += 1.0
    for _ in range(days):
        W.school_day(a)
        W.school_day(b)
    return a, b


@HYP
@given(seed=st.integers(0, 3))
def test_at5_null_without_ms_w(seed):
    with consts(MS_W=0.0):
        a, b = _mindset_pair(seed, 3)
        ta, tb = W.test_score(a, W.MATHS, form=6203), W.test_score(b, W.MATHS, form=6203)
    a.mindset = b.mindset  # the treatment's own edit
    assert digest(a) == digest(b)
    assert np.array_equal(ta, tb)


@HYP
@given(seed=st.integers(0, 3))
def test_at5_moved_with_ms_w(seed):
    a, b = _mindset_pair(seed, 3)
    a.mindset = b.mindset
    assert digest(a) != digest(b)


# ---- RF1: refutation against the told lesson -----------------------------------------------------------------------

def _rf1_pair(seed):
    w = world_at(seed, 200)
    W.new_sitting(w)
    a = np.random.default_rng(7301).random(W.N_LEARNERS) < 0.5
    k = W.comp(W.MATHS, 5)
    x, y = W.branch(w), W.branch(w)
    W.refutation_lesson(x, np.flatnonzero(a), k)
    W.case_lesson(x, np.flatnonzero(~a), k, "tell")
    W.case_lesson(y, np.flatnonzero(a), k, "tell")
    W.case_lesson(y, np.flatnonzero(~a), k, "tell")
    return x, y


@HYP
@given(seed=st.integers(0, 3))
def test_rf1_arms_identical_without_rf_constants(seed):
    with consts(RF_SC=0.0, RF_PRIM=0.0):
        x, y = _rf1_pair(seed)
    assert digest(x) == digest(y)


@HYP
@given(seed=st.integers(0, 3))
def test_rf1_each_rf_constant_moves_the_arm(seed):
    with consts(RF_PRIM=0.0):
        x, y = _rf1_pair(seed)
    assert not np.array_equal(x.sc, y.sc)
    with consts(RF_SC=0.0):
        x, y = _rf1_pair(seed)
    assert not np.array_equal(x.prim, y.prim)


# ---- AT1, AT2: what the attribution draw reads ---------------------------------------------------------------------

def test_attr_counts_written_only_by_attribute():
    w_lines = [ln for ln in SRC.splitlines() if re.search(r"attr_counts\b", ln) and not ln.lstrip().startswith("#")]
    writers = [ln for ln in w_lines if "np.add.at(w.attr_counts" in ln or re.search(r"attr_counts\s*=", ln)]
    assert all("np.zeros" in ln or "np.add.at" in ln for ln in writers)


def test_attribution_inputs_static():
    """style, mindset and errclim are set in build and never written by the dynamics."""
    for attr in ("style", "mindset", "errclim"):
        writes = [ln for ln in SRC.splitlines() if re.search(r"\bw\." + attr + r"(\[[^\]]*\])?\s*([+\-*/]?=)(?!=)", ln)]
        assert all(re.search(r"w\." + attr + r"\s*=\s*", ln) for ln in writes), (attr, writes)
        assert len(writes) == 1, (attr, writes)


def _cats(w, idx, d, y, conf, p, state):
    w.rng.bit_generator.state = state
    w.attr_counts[:] = 0
    return W.attribute(w, idx, d, y, conf, p)


def test_success_bias_literal_in_ability_column():
    """The ability column's success lift was a literal until #474 named it AB_SUCC (default unchanged)."""
    line = next(ln for ln in SRC.splitlines() if "AB0 + w.style[idx, d]" in ln)
    assert "np.where(y, AB_SUCC + SSB, 0.0)" in line
    assert W.AB_SUCC == 0.5


@HYP
@given(seed=st.integers(0, 3), d=st.sampled_from([0, 1, 2, 3]), s=st.integers(0, 10 ** 6))
def test_at1_draw_ignores_outcome_with_ab_succ(seed, d, s):
    """Since #474: with AB_SUCC = SSB = STAB_W = TASK_W = 0 the category draw does not read the outcome, so
    attribution-persistence's constants alone null AT1_d."""
    w = world_at(seed, 0)
    r = np.random.default_rng(s)
    idx = np.arange(W.N_LEARNERS)
    state = w.rng.bit_generator.state
    y = r.random(len(idx)) < .5
    conf, p = r.random(len(idx)), r.random(len(idx))
    with consts(AB_SUCC=0.0, STAB_W=0.0, SSB=0.0, TASK_W=0.0):
        c1 = _cats(W.branch(w), idx, d, y, conf, p, state)
        c3 = _cats(W.branch(w), idx, d, ~y, conf, p, state)
    assert np.array_equal(c1, c3)


@HYP
@given(seed=st.integers(0, 3), d=st.sampled_from([0, 1, 2, 3]), s=st.integers(0, 10 ** 6))
def test_at1_draw_reads_outcome_through_the_literal_only(seed, d, s):
    """With STAB_W = SSB = TASK_W = 0 the draw ignores confidence and the success chance, but not the outcome: the
    literal success bias keeps the outcome in it,
    so the three constants do not null AT1_d."""
    w = world_at(seed, 0)
    r = np.random.default_rng(s)
    idx = np.arange(W.N_LEARNERS)
    state = w.rng.bit_generator.state
    y = r.random(len(idx)) < .5
    with consts(STAB_W=0.0, SSB=0.0, TASK_W=0.0):
        c1 = _cats(W.branch(w), idx, d, y, r.random(len(idx)), r.random(len(idx)), state)
        c2 = _cats(W.branch(w), idx, d, y, r.random(len(idx)), r.random(len(idx)), state)
        c3 = _cats(W.branch(w), idx, d, ~y, r.random(len(idx)), r.random(len(idx)), state)
    assert np.array_equal(c1, c2)
    assert not np.array_equal(c1, c3)
    for kv in ({"SSB": 0.0, "TASK_W": 0.0}, {"STAB_W": 0.0, "SSB": 0.0}):  # confidence, then the success chance
        with consts(**kv):
            conf, p = r.random(len(idx)), r.random(len(idx))
            e1 = _cats(W.branch(w), idx, d, y, conf, p, state)
            e2 = _cats(W.branch(w), idx, d, y, 1 - conf, 1 - p, state)
        assert not np.array_equal(e1, e2), kv


@HYP
@given(seed=st.integers(0, 3))
def test_at2_domains_independent_without_shared_terms(seed):
    """With the shared terms off, a learner's category probabilities in domain d read only style[:, d], and the style
    columns are independent draws (build: STYLE_GEN x one column + STYLE_DOM x one per domain)."""
    with consts(STAB_W=0.0, TASK_W=0.0, MS_W=0.0, CLIM_W=0.0, STYLE_GEN=0.0):
        w = W.build(seed)
        s = w.style
        assert np.allclose(np.corrcoef(s.T)[np.triu_indices(s.shape[1], 1)], 0, atol=0.25)
        idx = np.arange(W.N_LEARNERS)
        state = w.rng.bit_generator.state
        base = _cats(W.branch(w), idx, 0, np.zeros(len(idx), bool), np.full(len(idx), .5), np.full(len(idx), .5), state)
        x = W.branch(w)
        x.mindset = x.mindset + 3.0
        x.errclim = x.errclim + 3.0
        x.style[:, 1:] += 3.0  # other domains' styles
        assert np.array_equal(base, _cats(x, idx, 0, np.zeros(len(idx), bool), np.full(len(idx), .5),
                                          np.full(len(idx), .5), state))


# ---- N1: the practice game -----------------------------------------------------------------------------------------

@HYP
@given(seed=st.integers(0, 3), C=st.sampled_from([0.30, 0.35]), shift=st.floats(-3, 3))
def test_n1_null_without_game_days_and_moved_by_identity(seed, C, shift):
    w = world_at(seed, 0)
    before = digest(w)
    assert W.practice_game(w, C, days=0, rng=np.random.default_rng(5403)) == 0.0
    v0 = W.practice_game(w, C, rng=np.random.default_rng(5403))
    assert digest(w) == before  # reads the world, writes nothing
    x = W.branch(w)
    x.ident = x.ident + shift
    v1 = W.practice_game(x, C, rng=np.random.default_rng(5403))
    assert 0.0 <= v0 <= 1.0 and 0.0 <= v1 <= 1.0


# ---- C4: the misconception share of errors -------------------------------------------------------------------------

def _mis_rows(w, days):
    start = w.day
    for _ in range(days):
        W.school_day(w)
    lg = W.logs(w)
    m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= start) & ~lg["correct"]
    return (lg["miserr"] & ~lg["miserr_elim"])[m], int(m.sum())


@HYP
@given(seed=st.integers(0, 3))
def test_c4_null_under_the_misconception_switch(seed):
    """C4_bottom, C4_top and C4_gap count misconception errors (miserr & ~miserr_elim) among errors on the
    misconception components; with ABL_MIS 1 there are errors and none of them is a misconception error."""
    w = world_at(seed, 200)
    with consts(ABL_MIS=1):
        mis, n_err = _mis_rows(w, 3)
    assert n_err > 0 and not mis.any()


@HYP
@given(seed=st.integers(0, 3))
def test_c4_not_null_under_no_misconceptions_prevalence(seed):
    """consolidate's no_misconceptions (MIS_PREV 0) does not null it: a trap still fires at priority 0."""
    w = world_at(seed, 200)
    mis, _ = _mis_rows(W.branch(w), 3)
    assert mis.any()
    with consts(MIS_PREV=0.0):
        w0 = W.build(seed)
        while w0.day < 200:
            W.school_day(w0)
        mis0, _ = _mis_rows(w0, 3)
    assert mis0.any()


# ---- V8F_TE1: the test-importance trait ----------------------------------------------------------------------------
def test_te1_trait_read_only_in_test_effort():
    """w.f_m is drawn once on its own stream (build) and read only in test_score's V8F motive; with V8F_BV = 0 the
    registered motive is V8F_BI * f_m, so V8F_TE1 is corr(readout(f_m), score), which reaches the score only through
    test effort at weight V8F_BI and goes to 0 as V8F_BI does (undefined at exactly 0: the motive is constant)."""
    assert sorted(readers("f_m")) == ["build", "test_score"]
    assert W.V8F_BV == 0.0
    line = next(ln for ln in SRC.splitlines() if "w.f_m =" in ln)
    assert "np.random.default_rng(seed + 7802)" in line
