"""HELP_DISP_SD, a stable difference between learners in how readily they ask for help: 0 (the default) is byte-identical to the
code before the switch, and its invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days equals the pre-switch world.py's (git show of the parent of the
        commit that added the switch; HEAD until it is first committed), every array, the log and the main stream's
        state byte for byte. On, it differs (the comparison can fail).
MEAN    help_mean is the mean of min(1, exp(a + s z)) over a standard normal z, by an independent quadrature (relative 1e-8).
HELD    the mean of help_spread over z is the chance it was given (relative 1e-6), cap included.
SHAPE   the result is a chance, never lower for a readier learner; 0 stays 0 and 1 stays 1; below the cap two learners'
        chances differ by exactly exp(s dz) (1e-9 on the log).
SCORES  one score per learner, the same from call to call, the cohort's normal quantiles; the world's main stream and its
        other arrays are untouched.
The tolerances stand for equalities that quadrature and bisection round.
    python3 checks/test_help_disp.py
"""
import importlib.util
import math
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402

sys.path.insert(0, str(ROOT / "checks"))
from earlier_defaults import take_d0085, take_d0087  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "HELP_DISP_SD = 0.0"
Q = settings(max_examples=100, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
PS = st.one_of(st.floats(1e-9, 1 - 1e-9), st.floats(-20, -.001).map(math.exp))
SS = st.floats(.05, 3)
X, WT = np.polynomial.legendre.leggauss(200)


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "HELP_DISP_SD" not in src
    tmp = MODEL / "_world_pre_help_disp_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_help_disp", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_help_disp"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and not k.startswith("_hd")}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["edges"] = b"".join(np.asarray(e).tobytes() for e in w.help_edges)
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    return state(w)


def test_off():
    ref = run(load_pre())
    assert W.HELP_DISP_SD == 0.0
    assert run(W) == ref, "HELP_DISP_SD 0 differs from the pre-switch code"
    W.HELP_DISP_SD = 1.75
    try:
        assert run(W) != ref, "HELP_DISP_SD 1.75 changed nothing: the comparison cannot fail"
    finally:
        W.HELP_DISP_SD = 0.0


def normal_mean(f, cut):
    """The mean of f(z) over a standard normal z, by Gauss-Legendre on each side of the cap's kink."""
    c, tot = min(max(cut, -12.0), 12.0), 0.0
    for lo, hi in ((-12.0, c), (c, 12.0)):
        z = (lo + hi) / 2 + (hi - lo) / 2 * X
        tot += float((f(z) * np.exp(-z * z / 2) * WT).sum()) * (hi - lo) / 2 / math.sqrt(2 * math.pi)
    return tot


@Q
@given(st.floats(-20, 8), SS)
def test_mean(a, s):
    want = normal_mean(lambda z: np.exp(np.minimum(0.0, a + s * z)), -a / s)
    assert abs(float(W.help_mean(a, s)) - want) <= 1e-8 * want


@Q
@given(PS, SS)
def test_held(p, s):
    a = float(np.log(W.help_spread(np.array([p]), s, -9.0)[0])) + 9 * s      # the constant, read where no cap acts
    assert abs(normal_mean(lambda z: W.help_spread(np.full(len(z), p), s, z), -a / s) - p) <= 1e-6 * p


@Q
@given(st.lists(PS, min_size=1, max_size=6), SS, st.floats(-6, 6), st.floats(0, 4))
def test_shape(p, s, z, dz):
    p = np.array(p + [0.0, 1.0, 1.3])
    x, y = W.help_spread(p, s, z), W.help_spread(p, s, z + dz)
    assert np.isfinite(x).all() and (x >= 0).all() and (y <= 1).all() and (x <= y).all()
    assert x[-3] == 0 and x[-2] == 1 and x[-1] == 1 and (x[:-3] > 0).all()
    b = y < 1
    b[-3:] = False
    assert np.allclose(np.log(y[b] / x[b]), s * dz, rtol=0, atol=1e-9)


def test_scores():
    W.N_LEARNERS, W.HELP_DISP_SD = 1500, 1.75
    try:
        w = W.build(1)
        before = state(w)
        r = np.random.default_rng(0)
        idx, p = r.permutation(1500), np.full(1500, .3)
        x = W.help_disp(w, idx, p)
        sub = idx[:400]
        assert np.array_equal(W.help_disp(w, sub, p[:400]), x[:400]) and state(w) == before
        assert abs(w._hd_z.mean()) < 1e-9 and abs(w._hd_z.std() - 1) < .01 and len(np.unique(w._hd_z)) == 1500
        assert abs(x.mean() / .3 - 1) < .01 and np.array_equal(np.argsort(w._hd_z[idx])[:100], np.argsort(x, kind="stable")[:100])
    finally:
        W.HELP_DISP_SD = 0.0


if __name__ == "__main__":
    for t in (test_off, test_mean, test_held, test_shape, test_scores):
        t()
    print("HELP_DISP_SD: PASS (OFF byte-identical to the code before the switch; MEAN, HELD, SHAPE, SCORES)")
