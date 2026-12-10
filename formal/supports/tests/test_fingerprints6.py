"""Target fingerprints, sixth batch (README §26): the claims checked on the code, with Hypothesis and SymPy.

    cd <repo> && OMP_NUM_THREADS=1 python3 -m pytest formal/supports/tests/test_fingerprints6.py -q

A fingerprint is §21's: a mechanism whose constants alone put the target's statistic at its null, whatever every other
constant is. Only states, draws and source lines are compared; no statistic is computed and no band is read (most of
these targets are held out). patterns.py is not imported (it reads private band files); its harness calls are repeated
here where needed.

* P3_d10 (`patterns.p3_far_transfer`): the treated arm trains chess, the control arm typing. The code names the two
  domains only in the domain enumeration and in the broad aptitudes' grouping (read only when `APT_S > 0`; 0 in the
  release base). Neither is taught, no misconception or composite is on either, and no constant is indexed by domain.
  So the two arms are exchangeable and the statistic's expectation is 0 whatever the constants: no mechanism moves it.
* P4_novice (`patterns.p4_assistance`): an assisted attempt adds a literal term to the logit
  (`test_p4_assist_literal_on_the_logit`) beside the load route (`GAMMA_R`), so no constant takes the assistance
  contrast to its null.
* M1_neither_gain (`patterns.m1_m2_discussion`): discussion changes a learner's state only in `_discussion_learning`;
  with `ROLE_GAIN_SOCIAL = 0`, `REFUTE_DISC = 0` and `MIS_PASS_DISC = 0` it changes nothing, so the discussion and
  control classes are one untreated world and the statistic's expectation is 0.
* LA_r (`patterns.la_formats`): on the same draws multiple choice and constructed response produce the same `q`; with
  `FAM_REC = 0` multiple choice is the affine map `c + (1 - c) q` of it, so the two true scores correlate exactly 1 and
  the disattenuated statistic sits at 1 up to its split-half estimator.
* P8_pre_gain: SymPy, the population covariance of a pre-test with its own gain.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=300")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import response as RSP
import world as W

HYP = settings(max_examples=5, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture,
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


# ---- P3: chess against typing ----------------------------------------------------------------------------------------
def test_p3_domains_named_only_in_enumeration_and_aptitude_grouping():
    lines = [ln.strip() for ln in SRC.splitlines() if re.search(r"\b(CHESS|TYPING)\b", ln)]
    assert len(lines) == 2
    assert lines[0].startswith("MATHS, SCIENCE, VERBAL, HISTORY, CHESS, TYPING = range(6)")
    assert lines[1].startswith("grp = {MATHS: 0, SCIENCE: 0, CHESS: 0, VERBAL: 1, HISTORY: 1}")
    i = SRC.index("grp = {MATHS")
    assert "if APT_S > 0:" in SRC[SRC.rfind("\n", 0, i - 200):i]
    assert W.APT_S == 0.0


def test_p3_no_domain_specific_constant_or_branch():
    assert W.CHESS not in W.TAUGHT and W.TYPING not in W.TAUGHT
    for k, v in vars(W).items():
        if k.isupper() and isinstance(v, (tuple, list, np.ndarray)):
            try:
                a = np.asarray(v, float)
            except (TypeError, ValueError):
                continue
            assert not (a.ndim >= 1 and a.shape[0] == W.N_DOMAINS), k
    assert not re.search(r"\bd (==|!=|>=|<=|<|>) [45]\b", SRC)


@HYP
@given(seed=st.integers(0, 3))
def test_p3_untaught_domains_carry_no_structure(seed):
    w = world_at(seed, 0)
    for d in (W.CHESS, W.TYPING):
        ks = set(range(W.comp(d, 0), W.comp(d, 0) + W.PER_DOMAIN))
        assert not ks & set(w.mis_comps)
        assert all(dd != d for dd, _ in w.hyper)


# ---- P4: assistance ----------------------------------------------------------------------------------------------------
def test_p4_assist_literal_on_the_logit():
    """Literals until #474 named them ASSIST_ETA and ASSIST_STEPS (defaults unchanged)."""
    line = next(ln for ln in SRC.splitlines() if "+ ASSIST_ETA * assist + boost" in ln)
    assert "ASSIST_ETA * assist" in line and W.ASSIST_ETA == 0.5
    load = next(ln for ln in SRC.splitlines() if "load = np.where(assist, np.maximum(0, un - ASSIST_STEPS), un)" in ln)
    assert "ASSIST_STEPS" in load and W.ASSIST_STEPS == 2


# ---- M1: discussion -----------------------------------------------------------------------------------------------------
def _state(w):
    out = [w.theta.copy()]
    for name in ("prim", "prim_peak"):
        if isinstance(getattr(w, name, None), np.ndarray):
            out.append(getattr(w, name).copy())
    return out


def _discussion_case(seed, s):
    w = world_at(seed, 200)
    r = np.random.default_rng(s)
    k = w.mis_comps[r.integers(len(w.mis_comps))]
    items = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
    item = int(r.choice(items[w.item_trap[items]] if w.item_trap[items].any() else items))
    perm = r.permutation(W.N_LEARNERS)
    a, b = perm[:100], perm[100:200]
    y = r.random(W.N_LEARNERS) < 0.4
    c = r.random(W.N_LEARNERS)
    return w, a, b, item, y, c


@HYP
@given(seed=st.integers(0, 2), s=st.integers(0, 10 ** 6))
def test_m1_discussion_changes_no_state_without_its_learning_terms(seed, s):
    w, a, b, item, y, c = _discussion_case(seed, s)
    before = _state(w)
    with consts(ROLE_GAIN_SOCIAL=0.0, REFUTE_DISC=0.0, MIS_PASS_DISC=0.0):
        W.discuss_pairs(w, a, b, item, y, c)
    for x, z in zip(before, _state(w)):
        assert np.array_equal(x, z)


@HYP
@given(seed=st.integers(0, 2), s=st.integers(0, 10 ** 6))
def test_m1_discussion_changes_state_at_release(seed, s):
    w, a, b, item, y, c = _discussion_case(seed, s)
    before = _state(w)
    na, nb = W.discuss_pairs(w, a, b, item, y, c)
    if (~y[a] & na).any() or (~y[b] & nb).any():
        assert not np.array_equal(before[0], w.theta)


# ---- LA: formats --------------------------------------------------------------------------------------------------------
def _formats(seed, fam_rec):
    rec = []
    orig = RSP.observed

    def spy(q, mc, *r, **kw):
        rec.append((np.array(q, copy=True), bool(np.all(mc))))
        return orig(q, mc, *r, **kw)

    w = world_at(seed, 200)
    W.new_sitting(w)
    b1, b2 = W.branch(w), W.branch(w)
    RSP.observed = spy
    try:
        with consts(FAM_REC=fam_rec):
            W.test_score(b1, W.MATHS, form=6101, fmt="mc", raw=True, n_items=20)
            W.test_score(b2, W.MATHS, form=6101, fmt="cr", raw=True, n_items=20)
    finally:
        RSP.observed = orig
    return rec


@HYP
@given(seed=st.integers(0, 3))
def test_la_formats_share_q_on_the_same_draws(seed):
    (q_mc, mc1), (q_cr, mc2) = _formats(seed, W.FAM_REC)
    assert mc1 and not mc2
    assert np.array_equal(q_mc, q_cr)


def test_la_mc_affine_in_q_without_familiarity():
    q, fam, lure, c = sp.symbols("q f l c", positive=True)
    rec = (1 - q) * 0 * fam * (1 - lure)
    assert sp.simplify(c + (1 - c) * (q + rec) - (c + (1 - c) * q)) == 0
    qs = np.linspace(0, 1, 11)
    got = RSP.observed(qs, np.ones(11, bool), 0.0, np.full(11, 0.7), np.full(11, 0.4))
    cc = RSP.observed(np.zeros(1), np.ones(1, bool))[0]
    assert np.allclose(got, cc + (1 - cc) * qs)
    # with familiarity on, the added term (1 - c)(1 - q) F fam (1 - lure) varies with the learner's familiarity
    got_f = RSP.observed(qs, np.ones(11, bool), 0.5, np.linspace(0, 1, 11), np.full(11, 0.4))
    assert not np.allclose(got_f, cc + (1 - cc) * qs)


def test_la_floors_keep_the_affine_map():
    assert W.FIX_GUESS_FLOOR == 1
    cc = RSP.observed(np.zeros(1), np.ones(1, bool))[0]
    assert float(RSP.floor(np.ones(1, bool))[0]) == cc and float(RSP.floor(np.zeros(1, bool))[0]) == 0.0


# ---- P8_pre_gain: SymPy -------------------------------------------------------------------------------------------------
def test_p8_pre_gain_covariance():
    """pre = T1 + e1, post = T2 + e2 with errors independent of everything: cov(pre, post - pre) =
    cov(T1, G) - var(e1), G = T2 - T1. Test error alone makes it negative; its null needs cov(T1, G) = var(e1), a
    balance between the observation's error and every term that makes growth depend on the starting level."""
    cTG, v1 = sp.symbols("c_TG v_e1", real=True)
    vT, cT2 = sp.symbols("v_T1 c_T1T2", real=True)
    cov = (cT2 - vT) - v1  # cov(T1 + e1, (T2 - T1) + (e2 - e1)) expanded with independent errors
    assert sp.simplify(cov - (cTG - v1)).subs(cTG, cT2 - vT) == 0
    assert sp.solve(sp.Eq(cTG - v1, 0), cTG) == [v1]
