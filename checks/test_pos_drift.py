"""The per-learner position drift (POS_DRIFT): off byte-identical to the code before it, and its invariants as property
tests on the simulator's own code.

    python3 checks/test_pos_drift.py

Needs hypothesis (checks/requirements-spec.txt). Identity leg: loads the pre-switch world.py (git show of the parent of
the commit that added `POS_DRIFT = 0`; HEAD until it is first committed), builds a world of 300 learners, runs twelve
school days and five sittings (fresh items, a fixed form given twice, the world's item table, multiple choice), and
compares every world array, every sitting's responses and the main stream's state byte for byte with the current code
at the defaults and with POS_DRIFT 1 at every spread 0; with spreads on, the sittings change and the main stream and
world arrays do not. Property tests (a world of N 120 from seed 3):

  I1  off-identity: POS_DRIFT 0 with any spreads, and POS_DRIFT 1 with every entry 0, give the same test scores and
      stream state as the defaults.
  I2  closed form and centring: the logit term is -s_d u_d (position - mean position) / 10 with u = pos_drift_u(seed);
      each learner's term sums to 0 over a sitting (its mean logit is unchanged); a subject past the tuple's end, or at
      spread 0, has no term.
  I3  own subject only and linear: subject d's drift is s_d u_d, so a change to another entry leaves it bit for bit.
  I4  sharing: the correlation of two subjects' drifts does not depend on their (positive) spreads and equals that of
      u, whose population value is POS_DRIFT_RHO; a sign check: a positive-drift learner's term falls with position.
  I5  the world's main stream is untouched with the term on (own stream keyed on the seed alone).
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st, HealthCheck

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402
from earlier_defaults import set_before_d0076, set_before_d0085, take_d0087  # noqa: E402

set_before_d0076(W)  # D0076: the pre-switch code reads V8E_PHI_U .975
set_before_d0085(W)  # D0085: and the six base values before their move

NAMES = ("POS_DRIFT", "POS_DRIFT_SD_BY_SUBJECT", "POS_DRIFT_RHO")
RESULTS = []
SET = dict(max_examples=25, deadline=None, suppress_health_check=list(HealthCheck))
spread = st.floats(0.05, 3.0, allow_nan=False)
rho = st.floats(0.0, 1.0, allow_nan=False)


class on:
    def __init__(self, **kw):
        self.kw = {"POS_DRIFT": 1, **kw}

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in NAMES}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


# ------------------------------------------------------------------------------------------------ identity
def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "POS_DRIFT = 0", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    tmp = MODEL / "_world_pre_posdrift_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_posdrift", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_posdrift"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    return m


def run(M, seed=0, n=300, days=12):
    old_n = M.N_LEARNERS
    M.N_LEARNERS = n
    try:
        w = M.build(seed)
        for _ in range(days):
            M.school_day(w)
        sits = [M.test_score(w, M.MATHS, raw=True)[0], M.test_score(w, M.MATHS, form=5, raw=True)[0],
                M.test_score(w, M.MATHS, form=5, raw=True)[0], M.test_score(w, M.SCIENCE, item_table=True, raw=True)[0],
                M.test_score(w, M.MATHS, fmt="mc", n_items=20)]
        out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
        out["sittings"] = b"".join(np.asarray(s).tobytes() for s in sits)
        out["rng"] = repr(w.rng.bit_generator.state)
    finally:
        M.N_LEARNERS = old_n
    return out


def identity():
    ref = run(load_pre())
    assert W.POS_DRIFT == 0 and W.POS_DRIFT_SD_BY_SUBJECT == ()
    assert run(W) == ref, "POS_DRIFT 0 differs from the pre-switch code"
    with on(POS_DRIFT_SD_BY_SUBJECT=(0.0, 0.0), POS_DRIFT_RHO=0.5):
        assert run(W) == ref, "POS_DRIFT 1 with every spread 0 differs from the pre-switch code"
    with on(POS_DRIFT_SD_BY_SUBJECT=(3.0, 3.0), POS_DRIFT_RHO=0.5):
        x = run(W)
    assert x["sittings"] != ref["sittings"], "the switch on changed no response: the comparison cannot fail"
    assert {k: v for k, v in x.items() if k != "sittings"} == {k: v for k, v in ref.items() if k != "sittings"}, \
        "the switch on changed the main stream or a world array"


# ------------------------------------------------------------------------------------------------ properties
os.environ["OVERRIDE"] = "N_LEARNERS=120"
W.N_LEARNERS = 120
WORLD = W.build(3)
SUBJ = (W.MATHS, W.SCIENCE, W.VERBAL, W.HISTORY)


def sit(d, n_items=20):
    b = W.branch(WORLD)
    return np.asarray(W.test_score(b, d, n_items=n_items)), b.rng.bit_generator.state


@settings(**SET)
@given(sm=spread, ss=spread, r=rho, d=st.sampled_from([W.MATHS, W.SCIENCE]))
def i1_off_identity(sm, ss, r, d):
    y0, st0 = sit(d)
    with on(POS_DRIFT=0, POS_DRIFT_SD_BY_SUBJECT=(sm, ss), POS_DRIFT_RHO=r):
        y1, st1 = sit(d)
    with on(POS_DRIFT_SD_BY_SUBJECT=(0.0, 0.0, 0.0), POS_DRIFT_RHO=r):
        y2, st2 = sit(d)
    assert np.array_equal(y0, y1) and np.array_equal(y0, y2) and st0 == st1 == st2


@settings(**SET)
@given(sm=st.floats(0.0, 3.0), ss=st.floats(0.0, 3.0), r=rho, n=st.integers(2, 60))
def i2_closed_form(sm, ss, r, n):
    with on(POS_DRIFT_SD_BY_SUBJECT=(sm, ss), POS_DRIFT_RHO=r):
        u = W.pos_drift_u(WORLD.seed)
        pos = np.arange(n, dtype=float)
        for d, s in ((W.MATHS, sm), (W.SCIENCE, ss), (W.VERBAL, 0.0), (W.HISTORY, 0.0)):
            t = W.pos_drift_eta(WORLD, d, n)
            want = -(s * u[:, d])[:, None] * ((pos - pos.mean()) / 10.0)[None, :] if s else np.zeros((W.N_LEARNERS, n))
            assert np.allclose(t, want, rtol=1e-12, atol=1e-15), (d, s)
            assert np.allclose(t.sum(axis=1), 0.0, atol=1e-9), (d, s)
            if not s:
                assert np.all(t == 0)


@settings(**SET)
@given(sm=spread, ss=spread, other=spread, r=rho)
def i3_own_subject(sm, ss, other, r):
    with on(POS_DRIFT_SD_BY_SUBJECT=(sm, ss), POS_DRIFT_RHO=r):
        a = W.pos_drift(WORLD, W.MATHS)
        u = W.pos_drift_u(WORLD.seed)
        assert np.allclose(a, sm * u[:, W.MATHS], rtol=1e-12, atol=0)
    with on(POS_DRIFT_SD_BY_SUBJECT=(sm, other), POS_DRIFT_RHO=r):
        b = W.pos_drift(WORLD, W.MATHS)
    assert np.array_equal(a, b)


@settings(**SET)
@given(r=rho, sm=spread, ss=spread, sm2=spread, ss2=spread)
def i4_sharing(r, sm, ss, sm2, ss2):
    def corr(a, b):
        with on(POS_DRIFT_SD_BY_SUBJECT=(a, b), POS_DRIFT_RHO=r):
            u = W.pos_drift_u(WORLD.seed)
            return (np.corrcoef(W.pos_drift(WORLD, W.MATHS), W.pos_drift(WORLD, W.SCIENCE))[0, 1],
                    np.corrcoef(u[:, W.MATHS], u[:, W.SCIENCE])[0, 1], W.pos_drift(WORLD, W.MATHS),
                    W.pos_drift_eta(WORLD, W.MATHS, 10))
    c1, uc, dr, t = corr(sm, ss)
    c2, _, _, _ = corr(sm2, ss2)
    assert abs(c1 - c2) < 1e-9 and abs(c1 - uc) < 1e-9, (c1, c2, uc)
    pos_ = dr > 0
    assert np.all(np.diff(t[pos_], axis=1) < 0) and np.all(np.diff(t[dr < 0], axis=1) > 0)


@settings(**SET)
@given(r=rho, sm=spread, ss=spread, d=st.sampled_from([W.MATHS, W.SCIENCE]))
def i5_stream(r, sm, ss, d):
    _, st0 = sit(d)
    with on(POS_DRIFT_SD_BY_SUBJECT=(sm, ss), POS_DRIFT_RHO=r):
        _, st1 = sit(d)
    assert st0 == st1


if __name__ == "__main__":
    for f in (identity, i1_off_identity, i2_closed_form, i3_own_subject, i4_sharing, i5_stream):
        try:
            f()
            check(f.__name__, True)
        except AssertionError as e:
            check(f.__name__, False, repr(e)[:300])
    if not all(ok for _, ok in RESULTS):
        sys.exit(1)
    print(f"all {len(RESULTS)} invariants hold")
