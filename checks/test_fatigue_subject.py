"""The per-subject fatigue spread (FAT_SD_BY_SUBJECT, FATIGUE only): its invariants as property tests on the simulator's
own code.

    python3 checks/test_fatigue_subject.py

Needs hypothesis (checks/requirements-spec.txt). Builds one world of N 120 from seed 3 (seconds). The invariants, each a
test below:

  I1  off-identity: FAT_SD_BY_SUBJECT () and any tuple whose entries all equal FAT_SD give byte-identical slopes, test
      scores and the world's stream state to FAT_SD alone (any FAT_SD, FAT_RHO, tuple length).
  I2  own subject only, closed form: with the tuple set, subject d's slope is STAMINA exp(s_d z_d - s_d^2 / 2) with
      s_d = fatigue_sd(d) and z = fatigue_z(seed); every subject's multiplier is that of its own spread alone, so a
      change to one entry leaves every other subject's slope bit for bit; a subject past the tuple's end uses FAT_SD;
      an entry of 0 gives STAMINA exactly.
  I3  sharing unchanged: the correlation of the log slopes across two subjects does not depend on their spreads (equal,
      to rounding, to the correlation of the latent z, whose population value is FAT_RHO).
  I4  scale: the SD of a subject's log slope is s_d times the SD of z_d (proportional, so monotone in s_d).
  I5  the world's stream is untouched with the tuple set (the draws come from fatigue_z's own stream).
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
SET = dict(max_examples=25, deadline=None, suppress_health_check=list(HealthCheck))
NAMES = ("FATIGUE", "FAT_SD", "FAT_RHO", "FAT_EXP", "FAT_TRAIN", "FAT_TRAIN_SCOPE", "FAT_BREAK", "FAT_RECOVER",
         "FAT_SD_BY_SUBJECT")
WORLD = W.build(3)
SUBJ = (W.MATHS, W.SCIENCE, W.VERBAL, W.HISTORY)
spread = st.floats(0.05, 3.0, allow_nan=False)
rho = st.floats(0.0, 1.0, allow_nan=False)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


class on:
    def __init__(self, **kw):
        self.kw = {"FATIGUE": 1, **kw}

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in NAMES}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


def slopes():
    th = np.zeros((W.N_LEARNERS, 1))
    return {d: W.fatigue_slope(WORLD, d, th) for d in SUBJ}


def sit(d):
    b = W.branch(WORLD)
    return np.asarray(W.test_score(b, d, n_items=20)), b.rng.bit_generator.state


@settings(**SET)
@given(sd=spread, r=rho, k=st.integers(0, 6), d=st.sampled_from([W.MATHS, W.SCIENCE]))
def i1_off_identity(sd, r, k, d):
    with on(FAT_SD=sd, FAT_RHO=r, FAT_SD_BY_SUBJECT=()):
        s0, (y0, st0) = slopes(), sit(d)
    with on(FAT_SD=sd, FAT_RHO=r, FAT_SD_BY_SUBJECT=(sd,) * k):
        s1, (y1, st1) = slopes(), sit(d)
    assert all(np.array_equal(s0[x], s1[x]) for x in SUBJ), (sd, r, k)
    assert np.array_equal(y0, y1) and st0 == st1, (sd, r, k)


@settings(**SET)
@given(sd=st.floats(0.0, 3.0), r=rho, sm=spread, ss=st.floats(0.0, 3.0), other=spread)
def i2_own_subject(sd, r, sm, ss, other):
    with on(FAT_SD=sd, FAT_RHO=r, FAT_SD_BY_SUBJECT=(sm, ss)):
        z = W.fatigue_z(WORLD.seed)
        a = slopes()
        assert W.fatigue_sd(W.VERBAL) == sd and W.fatigue_sd(W.MATHS) == sm and W.fatigue_sd(W.SCIENCE) == ss
        for d, s in ((W.MATHS, sm), (W.SCIENCE, ss), (W.VERBAL, sd), (W.HISTORY, sd)):
            want = W.STAMINA * np.exp(s * z[:, d] - s ** 2 / 2.0) if s else np.full(W.N_LEARNERS, W.STAMINA)
            assert np.allclose(a[d], want, rtol=1e-12, atol=0), (d, s)
            if not s:
                assert np.all(a[d] == W.STAMINA)
    with on(FAT_SD=sd, FAT_RHO=r, FAT_SD_BY_SUBJECT=(sm, other)):
        b = slopes()
    assert np.array_equal(a[W.MATHS], b[W.MATHS]) and np.array_equal(a[W.VERBAL], b[W.VERBAL])


@settings(**SET)
@given(r=rho, sm=spread, ss=spread, sm2=spread, ss2=spread)
def i3_sharing_unchanged(r, sm, ss, sm2, ss2):
    def corr(a, b):
        with on(FAT_RHO=r, FAT_SD_BY_SUBJECT=(a, b)):
            s = slopes()
            z = W.fatigue_z(WORLD.seed)
        return (np.corrcoef(np.log(s[W.MATHS]), np.log(s[W.SCIENCE]))[0, 1],
                np.corrcoef(z[:, W.MATHS], z[:, W.SCIENCE])[0, 1])
    c1, zc = corr(sm, ss)
    c2, _ = corr(sm2, ss2)
    assert abs(c1 - c2) < 1e-9 and abs(c1 - zc) < 1e-9, (c1, c2, zc)


@settings(**SET)
@given(r=rho, sm=spread, ss=spread)
def i4_scale(r, sm, ss):
    with on(FAT_RHO=r, FAT_SD_BY_SUBJECT=(sm, ss)):
        s = slopes()
        z = W.fatigue_z(WORLD.seed)
    for d, sd in ((W.MATHS, sm), (W.SCIENCE, ss)):
        assert abs(np.log(s[d]).std() - sd * z[:, d].std()) < 1e-9 * max(1.0, sd), (d, sd)


@settings(**SET)
@given(r=rho, sm=spread, ss=spread, d=st.sampled_from([W.MATHS, W.SCIENCE]))
def i5_stream(r, sm, ss, d):
    _, st0 = sit(d)
    with on(FAT_RHO=r, FAT_SD_BY_SUBJECT=(sm, ss)):
        y1, st1 = sit(d)
    assert st0 == st1


if __name__ == "__main__":
    for f in (i1_off_identity, i2_own_subject, i3_sharing_unchanged, i4_scale, i5_stream):
        try:
            f()
            check(f.__name__, True)
        except AssertionError as e:
            check(f.__name__, False, repr(e)[:300])
    if not all(ok for _, ok in RESULTS):
        sys.exit(1)
    print(f"all {len(RESULTS)} invariants hold")
