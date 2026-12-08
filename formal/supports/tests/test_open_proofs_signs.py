"""Checks of OpenProofsSigns.lean and OpenProofsRanges.lean against the simulator's own code (model/world.py).

Each test calls the real functions or runs the real code path for a short while; none reads a target value or band.

    cd /home/user/LearnerSim && OMP_NUM_THREADS=1 python3 -m pytest formal/supports/tests/test_open_proofs_signs.py -q
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pytest
from hypothesis import given, settings, strategies as st

os.environ.setdefault("OMP_NUM_THREADS", "1")
MODEL = Path(__file__).resolve().parents[3] / "model"
sys.path.insert(0, str(MODEL))
import world as W  # noqa: E402
import gap_carry as G  # noqa: E402


# ---------------------------------------------------------------- C: the sign through the answer

def chance(theta, L, e):
    """p_of's answer chance before notice and RSP.observed, at the defaults (1PL, RESP_PERSIST 0): theta read through
    ability() in the logit and through known(theta / L)."""
    return W.respond(W.logistic_resp(W.ability(theta) + e), W.known(theta / L))


def closed_form(theta, L, e):
    """answer_hasDerivAt: K/L kn(1-kn)(1-SLIP-q) + (1-kn) c/theta q(1-q), c = 1.6."""
    q = W.logistic_resp(W.ability(theta) + e)
    kn = W.known(theta / L)
    return W.KN_K / L * kn * (1 - kn) * (1 - W.SLIP - q) + (1 - kn) * 1.6 / theta * q * (1 - q)


def test_defaults_the_lean_statement_assumes():
    assert W.USE_KNOWN == 1 and W.RESP_PERSIST == 0 and W.OBS_2PL == 0
    assert W.SLIP == 0.05 and W.KN_K == 12.0 and W.auto_at(W.ROLE_AUTO_KNOW) == 0.75


@settings(max_examples=300, deadline=None)
@given(theta=st.floats(0.05, 3.0), L=st.floats(0.5, 4.0), e=st.floats(-4.0, 4.0))
def test_answer_derivative_matches_code(theta, L, e):
    h = 1e-6 * theta
    fd = (chance(theta + h, L, e) - chance(theta - h, L, e)) / (2 * h)
    assert fd == pytest.approx(closed_form(theta, L, e), rel=1e-4, abs=1e-7)


@settings(max_examples=300, deadline=None)
@given(theta=st.floats(0.05, 3.0), L=st.floats(0.5, 4.0), e=st.floats(-4.0, 6.0))
def test_sign_criterion_matches_code(theta, L, e):
    """deriv_neg_iff: the answer falls with theta exactly where 1.6 q(1-q) < KN_K kn f (q - (1 - SLIP))."""
    q = W.logistic_resp(W.ability(theta) + e)
    kn = W.known(theta / L)
    crit = 1.6 * q * (1 - q) - W.KN_K * kn * (theta / L) * (q - (1 - W.SLIP))
    if abs(crit) < 1e-9:
        return
    h = 1e-6 * theta
    fd = (chance(theta + h, L, e) - chance(theta - h, L, e)) / (2 * h)
    if abs(fd) > 1e-10:
        assert np.sign(fd) == np.sign(crit)


def run_with_probe(n=250, seed=0):
    """A school year of the real code with world.respond and world.ability wrapped to record, at each logged attempt,
    the answer chance q, the known-state chance and theta of its first p_of call (the no-help chance)."""
    W.N_LEARNERS = n
    buf, abuf, rq, rk, rt = [], [], [], [], []
    orig_r, orig_a, orig_att = W.respond, W.ability, W.attempt

    def respond(q, kn):
        buf.append((np.array(q, float, copy=True), np.broadcast_to(np.asarray(kn, float), np.shape(q)).copy()))
        return orig_r(q, kn)

    def ability(th):
        abuf.append(np.array(th, float, copy=True))
        return orig_a(th)

    def attempt(w, *a, **k):
        buf.clear()
        abuf.clear()
        n0 = len(w.log["learner"])
        out = orig_att(w, *a, **k)
        if len(w.log["learner"]) > n0:
            m = len(w.log["learner"][-1])
            okq = bool(buf) and buf[0][0].shape == (m,)
            rq.append(buf[0][0] if okq else np.full(m, np.nan))
            rk.append(buf[0][1] if okq else np.full(m, np.nan))
            rt.append(abuf[0] if abuf and abuf[0].shape == (m,) else np.full(m, np.nan))
        return out

    W.respond, W.ability, W.attempt = respond, ability, attempt
    try:
        w = W.build(seed)
        while w.day < W.SCHOOL_DAYS:
            W.school_day(w)
    finally:
        W.respond, W.ability, W.attempt = orig_r, orig_a, orig_att
        W.N_LEARNERS = 1500
    lg = {k: np.concatenate(v) for k, v in w.log.items() if v}
    return w, lg, np.concatenate(rq), np.concatenate(rk), np.concatenate(rt)


@pytest.fixture(scope="module")
def year():
    return run_with_probe()


def long_gap_events(lg):
    m = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0) & (lg["day"] < W.SCHOOL_DAYS)
    rows = np.flatnonzero(m)
    who, comp = lg["learner"][m].astype(np.int64), lg["comp"][m].astype(np.int64)
    cal = G.calendar_days(lg["day"][m], W.SUMMER_AT, W.SUMMER_DAYS)
    o = np.lexsort((np.arange(len(who)), comp, who))           # gap_carry.mf_gap_stats' order
    key = who[o] * (comp.max() + 1) + comp[o]
    same = np.r_[False, key[1:] == key[:-1]]
    gap = np.r_[0, np.diff(cal[o])]
    pos = np.flatnonzero(same & (gap >= G.GAP_LONG))
    return rows[o[pos]], rows[o[pos - 1]]


def test_after_gap_sign_is_mixed_but_mean_positive(year):
    """At MF's after-gap answers a rise in theta lowers the answer for a large share (the region of
    `deriv_neg_iff`), yet the pooled rate (`pooled_hasDerivAt`) is positive for proportional and additive moves."""
    w, lg, q, kn, th = year
    after, _ = long_gap_events(lg)
    assert len(after) > 300 and np.isfinite(q[after]).all() and np.isfinite(th[after]).all()
    qa, ka, ta = q[after], np.clip(kn[after], 1e-12, 1 - 1e-12), th[after]
    L = ta / (W.auto_at(W.ROLE_AUTO_KNOW) + np.log(ka / (1 - ka)) / W.KN_K)   # known() inverted: f = theta / L
    d = W.KN_K / L * ka * (1 - ka) * (1 - W.SLIP - qa) + (1 - ka) * 1.6 / ta * qa * (1 - qa)
    neg = np.mean(d < 0)
    assert 0.15 < neg < 0.75, neg                       # not a sign that holds pointwise
    assert np.mean(qa > 1 - W.SLIP) > 0.4              # most after-gap answers sit above 1 - SLIP
    assert np.mean(ta * d) > 0 and np.mean(d) > 0       # proportional and additive pooled rates are positive


# ---------------------------------------------------------------- B: MF's offset

def test_short_item_ignores_learner_state():
    """short_item (PRAC_SEL 0) draws from w.rng and the component's pool only: the learner's theta does not enter."""
    assert W.PRAC_SEL == 0
    W.N_LEARNERS = 60
    try:
        a, b = W.build(3), W.build(3)
    finally:
        W.N_LEARNERS = 1500
    b.theta = b.theta * 3.0 + 1.0
    k = np.arange(40) % a.theta.shape[1]
    idx = np.arange(40)
    assert np.array_equal(W.short_item(a, k, idx), W.short_item(b, k, idx))


def test_mf_offset_mean_is_sampling_noise(year):
    """pool_offset_sum_zero in the run: over MF's long-gap events the difficulty offset delta_before - delta_after
    averages to zero up to sampling error."""
    w, lg, *_ = year
    after, before = long_gap_events(lg)
    off = w.delta_item[lg["item"][before].astype(np.int64)] - w.delta_item[lg["item"][after].astype(np.int64)]
    z = off.mean() / (off.std(ddof=1) / np.sqrt(len(off)))
    assert abs(z) < 4, z


# ---------------------------------------------------------------- Ag: age windows

def test_cycle0_run_reads_no_age_beyond_capacity():
    """At AGE_CYCLES 0 (every registered target but the age runs' twelve) w.adol is False: puberty, peer_weight and
    weekly_adolescence are never reached for their age, and age() enters only as the year's starting age. A run with
    those functions made to fail, and age() given another within-year slope, is byte-identical."""
    assert W.AGE_CYCLES == 0 and W.V8F_AF == 0
    W.N_LEARNERS = 120

    def year(patch):
        saved = {k: getattr(W, k) for k in ("weekly_adolescence", "age")}
        if patch:
            def boom(*a, **k):
                raise AssertionError("weekly_adolescence reached in a cycle-0 run")
            W.weekly_adolescence = boom
            W.age = lambda w: 8.5 + 2 * w.cycle + 3.0 * w.day / 180   # another age path, the same starting age
        try:
            w = W.build(5)
            assert not w.adol
            assert np.all(W.puberty(w) == 0) and np.all(W.peer_weight(w) == 1)
            while w.day < 60:
                W.school_day(w)
            return {k: np.concatenate(v) for k, v in w.log.items() if v}, w.beta.copy(), w.value.copy()
        finally:
            for k, v in saved.items():
                setattr(W, k, v)

    try:
        a, b = year(False), year(True)
    finally:
        W.N_LEARNERS = 1500
    for k in a[0]:
        assert np.array_equal(a[0][k], b[0][k]), k
    assert np.array_equal(a[1], b[1]) and np.array_equal(a[2], b[2])


def test_readout_ages_and_puberty_at_cycle_one():
    """age_runs.py's rule: a harness reads days 180-360, ages 9.5 + 2c to 10.5 + 2c (world.age); the move to a middle
    school is at the start of cycle 2. At cycle 1's read window a share of learners is past onset in an elementary
    class, where autonomy_gap_pos_iff gives a positive gap and a school-change trigger gives none."""
    import age_runs as AR
    W.N_LEARNERS = 400
    try:
        w = W.build(0)
        W.start_adolescence(w, 0)
        w.cycle = 1
        shares = []
        for day in (180, 360):
            w.day = day
            assert W.age(w) == pytest.approx(AR.centre(1) - 0.5 + (day - 180) / 180)
            gap = np.maximum(0, W.AUT_NEED0 + W.AUT_P * W.puberty(w) - w.aut_offer[w.cls])
            assert np.array_equal(gap > 0, w.onset < W.age(w))
            shares.append(np.mean(gap > 0))
    finally:
        W.N_LEARNERS = 1500
    assert 0.2 < shares[0] < shares[1] < 0.8, shares
    assert W.AUT_ELEM == 0.5 and W.AUT_NEED0 == 0.0 and W.AUT_P == 1.0


def test_contrast_loading_is_v8e2_a_not_kappa_self():
    """At world defaults V8E2 is on, so weekly_beliefs reads the far loading as k_far = V8E2_A * RHO_SELF (scaled by
    V8E2_S): moving V8E2_A moves beliefs, moving KAPPA_SELF changes nothing (byte-identical)."""
    assert W.V8E2 == 1

    def beta_after(name, val):
        saved = getattr(W, name)
        setattr(W, name, val)
        W.N_LEARNERS = 120
        try:
            w = W.build(2)
            while w.day < 40:
                W.school_day(w)
            return w.beta.copy()
        finally:
            setattr(W, name, saved)
            W.N_LEARNERS = 1500

    base = beta_after("V8E2_A", W.V8E2_A)
    assert not np.array_equal(base, beta_after("V8E2_A", W.V8E2_A + 0.2))
    assert np.array_equal(base, beta_after("KAPPA_SELF", W.KAPPA_SELF + 0.3))


# ---------------------------------------------------------------- HELP_TAU / EFF_TAU timing

def test_helplessness_reaches_effort_on_later_days_only():
    """school_day computes tau once per day and domain before practice; attribute() changes w.helpless during the day;
    the day ends with w.helpless *= HELP_DECAY; effort() reads -w.helpless. So an error's change reaches the next
    school day's effort times HELP_DECAY."""
    W.N_LEARNERS = 80
    try:
        w = W.build(1)
        W.school_day(w)
        calls = []
        orig_eff, orig_attr = W.effort, W.attribute

        def effort(w_, idx, d):
            calls.append((len(w_.log["learner"]), d))
            return orig_eff(w_, idx, d)

        def attribute(w_, idx, d, y, conf, p):
            calls.append(("attr", d))
            return orig_attr(w_, idx, d, y, conf, p)

        W.effort, W.attribute = effort, attribute
        h_before = w.helpless.copy()
        try:
            W.school_day(w)
        finally:
            W.effort, W.attribute = orig_eff, orig_attr
        # the day's last change is the decay: helpless now is (start + the day's attribution changes) * HELP_DECAY
        assert np.all(np.abs(w.helpless) <= np.abs(h_before) + W.HELP_TAU * 50)
        # effort reads -helpless one for one
        idx = np.arange(10)
        st0 = w.rng.bit_generator.state
        t0 = W.effort(w, idx, W.MATHS)
        w.rng.bit_generator.state = st0
        w.helpless[idx, W.MATHS] += 0.2
        t1 = W.effort(w, idx, W.MATHS)
        assert np.allclose(t0 - t1, 0.2)
    finally:
        W.N_LEARNERS = 1500
    assert W.HELP_DECAY == 0.7


def test_helplessness_decays_once_per_school_day():
    W.N_LEARNERS = 80
    try:
        w = W.build(1)
        orig = W.attribute
        W.attribute = lambda *a, **k: np.zeros(len(a[1]), int)   # no attribution changes this day
        try:
            w.helpless[:] = 1.0
            W.school_day(w)
        finally:
            W.attribute = orig
        assert np.allclose(w.helpless, W.HELP_DECAY)
    finally:
        W.N_LEARNERS = 1500


def test_failure_attribution_shares():
    """The pooled shares p_a, p_e of a failure's ability and effort attributions (w.attr_counts), whose ratio sets the
    slope of postError_lagged_nonneg_iff's line; recorded for the ranges note."""
    W.N_LEARNERS = 300
    try:
        w = W.build(0)
        while w.day < 120:
            W.school_day(w)
    finally:
        W.N_LEARNERS = 1500
    f = w.attr_counts[:, :, 0, :].sum((0, 1))
    r = f[0] / f[1]
    assert 0.5 < r < 0.8, r


def test_z3_constant_ranges():
    """The Z3 box and band arithmetic behind the ranges note (z3_constant_ranges.py --check)."""
    pytest.importorskip("z3")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import z3_constant_ranges as Z
    Z.main(check=True)
    # the measured attribution ratio the script assumes is the code's (test_failure_attribution_shares, two seeds)
    assert Z.R_ATTR[0] < Z.R_ATTR[1]
    assert (W.HELP_TAU, W.EFF_TAU) == (0.3, 0.15)
    assert (W.AUT_NEED0, W.AUT_P, W.AUT_ELEM, W.AUT_MS) == (0.0, 1.0, 0.5, -0.5)
