"""FADE_SPEED_C, a speed of quick fading for each learner and skill: 0 (the default) is byte-identical to the code before the switch, and its
invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after eight school days and a two-week gap equals the pre-switch world.py's (git show of the parent of the
        commit that added the switch; HEAD until it is first committed), every array, the log and the main stream's state byte for byte.
        On, it differs (the comparison can fail), and the main stream's state after build is the same.
SPEEDS  every speed is finite and at least 0; over 80,000 their mean is 1 and their variance 1 / c, each within 5 standard errors; two skills
        of one learner are unrelated (within 5 standard errors of no correlation).
EACH    one trace keeps exp(-v t / S), within 4 ulps of v t / S; the share kept is in [0, 1], never rises with time, and at one
        moment is no larger for a faster trace.
GROUP   the average over traces nobody touches is (1 + t / (c S))^-c, within 5 standard errors.
STEPS   fading day by day or in one jump leaves the same share, bit for bit.
RECALL  a success after a gap multiplies the stability by 1 + (m - 1)(1 - R) / (1 - 1/e), R the trace's own share kept; at no gap, by 1.
REFUSED a shape below 0 or not finite, another memory rule, and the two rules that read S as the time a trace lasts.
Each invariant is also run on a broken version of the rule, which must fail it.

Not claimed: that learners differ this way, or any value of c.

    python3 checks/test_fade_speed.py
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

Q = settings(max_examples=60, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
LINE = "FADE_SPEED_C = 0.0"
SHAPES, SEEDS = st.floats(.2, 5), st.integers(0, 10 ** 6)
Q = settings(Q, report_multiple_bugs=False)                   # one plain AssertionError, which the broken versions are caught by
N, K = 2000, 40


def load(src, name):
    tmp = MODEL / f"_{name}_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location(name, tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "FADE_SPEED_C" not in src
    return load(src, "world_pre_fade")


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def test_off():
    def run(M):
        M.N_LEARNERS = 300
        w = M.build(0)
        first = repr(w.rng.bit_generator.state)
        for _ in range(8):
            M.school_day(w)
        w.day += 10
        M.decay_to(w, M.calendar(w.day))
        return state(w), first
    ref, first = run(load_pre())
    assert W.FADE_SPEED_C == 0
    assert run(W)[0] == ref, "off differs from the pre-switch code"
    W.FADE_SPEED_C = .5
    try:
        on, first_on = run(W)
        assert on != ref and first_on == first, "on changed nothing, or it moved the build's draws"
    finally:
        W.FADE_SPEED_C = 0.0


class Traces:
    """n learners by k skills, each with one quick trace: what the memory rule reads, and no more."""

    def __init__(self, M, seed, S, n=N, k=K):
        self.seed, self.theta = seed, np.zeros((n, k))
        M._g9_m1_init(self)
        self.g9_S[:], self.g9_seen[:], self.g9_succ[:] = S, True, True
        self.i, self.k = (x.ravel() for x in np.indices((n, k)))

    def kept(self, M, t):
        return M._g9_m1_ret(self, self.i, self.k, t).reshape(self.theta.shape)


def law(fn):
    """Run one invariant on a module with the switch set to the drawn shape, and off again after."""
    def on(M):
        try:
            fn(M)
        finally:
            M.FADE_SPEED_C = 0.0
    on.__name__ = fn.__name__
    return on


@law
def speeds(M):
    @Q
    @given(SHAPES, SEEDS)
    def t(c, seed):
        M.FADE_SPEED_C = c
        v = M.fade_speed(Traces(M, seed, 2.0))
        assert np.isfinite(v).all() and (v >= 0).all()
        assert abs(v.mean() - 1) < 5 * (1 / c / v.size) ** .5
        assert abs(v.var() - 1 / c) < 5 / c * ((2 + 6 / c) / v.size) ** .5            # a gamma's excess kurtosis is 6 / c
        a, b = v[:, 0], v[:, 1]
        z = (a - a.mean()) * (b - b.mean())
        assert abs(z.mean()) < 5 * z.std() / len(z) ** .5
    t()


@law
def each(M):
    @Q
    @given(SHAPES, SEEDS, st.floats(.1, 300), st.floats(0, 400), st.floats(0, 400))
    def t(c, seed, S, t1, t2):
        M.FADE_SPEED_C = c
        w, lo, hi = Traces(M, seed, S, 40, 5), min(t1, t2), max(t1, t2)
        v, a, b = M.fade_speed(w), w.kept(M, lo), w.kept(M, hi)
        x = v * hi / S
        big = x < 700                                                                 # beyond it exp leaves the normal numbers
        assert (np.abs(b - np.exp(-x))[big] <= (4 * np.spacing(np.maximum(x, 1)) * np.exp(-x) + np.spacing(np.exp(-x)))[big]).all()
        assert (b >= 0).all() and (a <= 1).all() and (b <= a).all()
        order = np.argsort(v.ravel(), kind="stable")
        assert (np.diff(b.ravel()[order]) <= 0).all()
    t()


@law
def group(M):
    @Q
    @given(SHAPES, SEEDS, st.floats(.5, 100), st.floats(.5, 200))
    def t(c, seed, S, days):
        M.FADE_SPEED_C = c
        r = Traces(M, seed, S).kept(M, days)
        want = (1 + days / (c * S)) ** -c
        both = (1 + 2 * days / (c * S)) ** -c                                         # the mean of r squared, by the same arithmetic
        assert abs(r.mean() - want) < 5 * (max(both - want ** 2, 0) / r.size) ** .5 + 1e-12
    t()


@law
def steps(M):
    @Q
    @given(SHAPES, st.integers(0, 3), st.integers(1, 60))
    def t(c, seed, days):
        M.FADE_SPEED_C, M.N_LEARNERS = c, 60
        w = M.build(seed)
        M.case_lesson(w, np.arange(60), 7, "tell")
        a, b, now = M.branch(w), M.branch(w), M.calendar(w.day)
        for d in range(1, days + 1):
            M.decay_to(a, now + d)
        M.decay_to(b, now + days)
        assert np.array_equal(a.g9_ret, b.g9_ret) and np.array_equal(a.g9_v, b.g9_v)
        assert (b.theta[:, 7] >= w.theta0[:, 7] - 1e-12).all()
    t()


@law
def recall(M):
    @Q
    @given(SHAPES, SEEDS, st.floats(.5, 100), st.floats(0, 200))
    def t(c, seed, S, gap):
        M.FADE_SPEED_C = c
        w = Traces(M, seed, S, 40, 5)
        R = np.exp(-M.fade_speed(w) * gap / S).ravel()
        M._g9_m1_event(w, w.i, w.k, 1, R, gap)
        want = S * (1 + (M.G9_M1_M - 1) * (1 - R) / (1 - np.exp(-1.0)))
        assert np.allclose(w.g9_S.ravel(), want, rtol=1e-12, atol=0)
        assert (w.g9_S >= S).all() and (gap > 0 or (w.g9_S == S).all())
    t()


# What a broken version does, the code it changes, and the invariant that must catch it.
BROKEN = [
    ("the mean speed is the shape, not 1", "standard_gamma(FADE_SPEED_C, w.theta.shape) / FADE_SPEED_C", "standard_gamma(FADE_SPEED_C, w.theta.shape)", speeds),
    ("a learner has one speed for every skill", "standard_gamma(FADE_SPEED_C, w.theta.shape) / FADE_SPEED_C",
     "standard_gamma(FADE_SPEED_C, (len(w.theta), 1)) / FADE_SPEED_C * np.ones(w.theta.shape)", speeds),
    ("everybody fades at one speed", "standard_gamma(FADE_SPEED_C, w.theta.shape) / FADE_SPEED_C", "standard_gamma(1e6, w.theta.shape) / 1e6", group),
    ("the speed divides", "np.exp(-fade_speed(w)[i, k] * np", "np.exp(-1 / fade_speed(w)[i, k] * np", each),
    ("the speeds are drawn again each time", "    if getattr(w, 'g9_v', None) is None:\n        w.g9_v = np.random.default_rng([int(w.seed), 7418])",
     "    if True:\n        w.g9_v = np.random.default_rng()", steps),
    ("a recall ignores the speed", "Rt = np.where(seen, _g9_m1_ret(w, i, k, cal), 0.0)", "pass", recall),
]


def test_invariants():
    for f in (speeds, each, group, steps, recall):
        f(W)


def test_refused():
    for sets in ({"FADE_SPEED_C": -1.0}, {"FADE_SPEED_C": float("nan")}, {"FADE_SPEED_C": float("inf")}, {"FADE_SPEED_C": .5, "G9": 0},
                 {"FADE_SPEED_C": .5, "G9": 1}, {"FADE_SPEED_C": .5, "G9_TT": 1, "G9_TT_MU": .02}, {"FADE_SPEED_C": .5, "G9_CONS": 4, "G9_CONS_K": .02}):
        old = {k: getattr(W, k) for k in sets}
        try:
            for k, v in sets.items():
                setattr(W, k, v)
            W.N_LEARNERS = 60
            W.build(0)
        except W.ConfigError as e:
            assert "FADE_SPEED_C" in str(e), str(e)
        else:
            raise AssertionError(f"{sets} was built")
        finally:
            for k, v in old.items():
                setattr(W, k, v)


def test_broken_versions_are_caught():
    src = (MODEL / "world.py").read_text()
    for j, (what, old, new, f) in enumerate(BROKEN):
        assert src.count(old) == 1, f"{what}: the code it changes is there {src.count(old)} times"
        bad = load(src.replace(old, new), f"world_broken_fade_{j}")
        try:
            f(bad)
        except AssertionError:
            continue
        raise AssertionError(f"not caught: {what}")


def main() -> int:
    bad, tests = 0, [test_off, test_invariants, test_refused, test_broken_versions_are_caught]
    for t in tests:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL  {t.__name__}: {str(e)[:900]}")
    print(f"FADE SPEED {'PASS' if not bad else 'FAIL'}: {len(tests) - bad} of {len(tests)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
